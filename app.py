import streamlit as st
import pandas as pd
import joblib
import streamlit_authenticator as stauth
import plotly.graph_objects as go
from fpdf import FPDF
from db_utils import log_prediction

# --- Authentication Setup ---
credentials = {
    "usernames": {
        "Shrutika": {
            "name": "Shrutika",
            "password": "$2b$12$7GroB670rJ3ygz8e54IbFu/RQvhbjlXsMF5kAh.6rJeS9GMvvtkaC"
        }
    }
}

authenticator = stauth.Authenticate(
    credentials,
    "cookie_name",
    "signature_key",
    cookie_expiry_days=1
)

# ✅ Render login form (returns nothing)
authenticator.login(location="sidebar", key="Login")

# ✅ Get login info from session state
name = st.session_state.get("name")
auth_status = st.session_state.get("authentication_status")
username = st.session_state.get("username")

# --- Login check ---
if auth_status is None:
    st.warning("Please enter your username and password")
    st.stop()
elif auth_status is False:
    st.error("Incorrect username or password")
    st.stop()

authenticator.logout("Logout", "sidebar")
st.sidebar.success(f"Welcome, {name}!")

st.title(">>> Lead Conversion Predictor <<<")

# --- Load model and encoders ---
model = joblib.load('models/best_model.joblib')
label_encoders = joblib.load('models/label_encoders.joblib')

# --- Single Lead Prediction ---
st.header("Single Lead Prediction")

lead_name = st.text_input("Lead Name")
company_size = st.selectbox("Company Size", label_encoders['company_size'].classes_)
industry = st.selectbox("Industry", label_encoders['industry'].classes_)
region = st.selectbox("Region", label_encoders['region'].classes_)
traffic_source = st.selectbox("Traffic Source", label_encoders['traffic_source'].classes_)

site_visits = st.slider("Site Visits", 0, 20, 5)
avg_session_duration = st.slider("Avg. Session Duration (min)", 0.0, 30.0, 5.0)
emails_opened = st.slider("Emails Opened", 0, 10, 2)
demo_requested = st.radio("Demo Requested?", [0, 1])

if st.button("Predict Conversion"):
    input_df = pd.DataFrame([{
        'company_size': company_size,
        'industry': industry,
        'region': region,
        'traffic_source': traffic_source,
        'site_visits': site_visits,
        'avg_session_duration': avg_session_duration,
        'emails_opened': emails_opened,
        'demo_requested': demo_requested
    }])

    for col in ['company_size', 'industry', 'region', 'traffic_source']:
        input_df[col] = label_encoders[col].transform(input_df[col])

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1] * 100
    result = "Likely to Convert" if prediction == 1 else "Not Likely to Convert"

    if probability >= 90:
       action = "🟢 Follow Up"
    elif probability >= 0.01:
       action = "🟡 Re-target"
    else:
       action = "🔴 Ignore"
    st.info(f"Predicted probability: {probability:.2f}%")



    st.subheader("Prediction Result")
    st.success(f"**{lead_name or 'This lead'}** is {result} with **{probability:.2f}%** conversion probability.\n\nSuggested Action: **{action}**")

    engagement_score = emails_opened + site_visits + avg_session_duration
    log_prediction(lead_name or "Unnamed", engagement_score, prediction, probability)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=probability,
        title={'text': "Conversion Probability (%)"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 75], 'color': "gold"},
                {'range': [75, 100], 'color': "lightgreen"}
            ],
        }
    ))
    st.plotly_chart(fig)

# --- Bulk CSV Upload ---
st.markdown("---")
st.header("Bulk Prediction: Upload CSV")
uploaded_file = st.file_uploader("Upload a CSV file with leads", type="csv")

if uploaded_file is not None:
    df_uploaded = pd.read_csv(uploaded_file)
    st.write("Preview:", df_uploaded.head())

    required_cols = ['company_size', 'industry', 'region', 'traffic_source',
                     'site_visits', 'avg_session_duration', 'emails_opened', 'demo_requested']

    if all(col in df_uploaded.columns for col in required_cols):
        for col in ['company_size', 'industry', 'region', 'traffic_source']:
            df_uploaded[col] = df_uploaded[col].apply(
                lambda x: label_encoders[col].transform([x])[0] if x in label_encoders[col].classes_ else -1)

        df_uploaded = df_uploaded[df_uploaded[required_cols].ne(-1).all(axis=1)]

        predictions = model.predict(df_uploaded[required_cols])
        probabilities = model.predict_proba(df_uploaded[required_cols])[:, 1] * 100

        df_uploaded['Prediction'] = ["Likely to Convert" if p == 1 else "Not Likely" for p in predictions]
        df_uploaded['Conversion Probability (%)'] = probabilities.round(2)

        for row, pred, prob in zip(df_uploaded.itertuples(), predictions, probabilities):
            engagement_score = row.emails_opened + row.site_visits + row.avg_session_duration
            name = getattr(row, 'name', f"Lead_{row.Index}")
            log_prediction(name, engagement_score, pred, prob)

        def get_action(prob):
            if prob >= 75: return "Follow Up"
            elif prob >= 50: return "Re-target"
            else: return "Ignore"

        df_uploaded['Suggested Action'] = df_uploaded['Conversion Probability (%)'].apply(get_action)

        st.subheader("Prediction Results")
        st.dataframe(df_uploaded)

        # --- Filters ---
        st.markdown("---")
        st.subheader("Filter Results")
        industry_filter = st.multiselect("Industry", df_uploaded['industry'].unique())
        source_filter = st.multiselect("Traffic Source", df_uploaded['traffic_source'].unique())
        prob_range = st.slider("Conversion Probability Range (%)", 0, 100, (50, 100))

        filtered_df = df_uploaded.copy()
        if industry_filter:
            filtered_df = filtered_df[filtered_df['industry'].isin(industry_filter)]
        if source_filter:
            filtered_df = filtered_df[filtered_df['traffic_source'].isin(source_filter)]
        filtered_df = filtered_df[
            (filtered_df['Conversion Probability (%)'] >= prob_range[0]) &
            (filtered_df['Conversion Probability (%)'] <= prob_range[1])
        ]

        st.subheader("Filtered Results")
        st.dataframe(filtered_df)

        csv = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Filtered Results", csv, "filtered_predictions.csv")

        if st.button("Download All as PDF"):
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt="Lead Conversion Report", ln=True, align='C')
            pdf.ln(10)
            for _, row in filtered_df.iterrows():
                name_col = row.get('name') or row.get('lead_name') or 'Unnamed Lead'
                line = f"{name_col}: {row['Prediction']} (Prob: {row['Conversion Probability (%)']}%) → {row['Suggested Action']}"
                pdf.cell(200, 10, txt=line, ln=True)
            pdf.output("filtered_report.pdf", 'F')
            with open("filtered_report.pdf", "rb") as f:
                st.download_button("Download PDF Report", f, file_name="filtered_report.pdf", mime="application/pdf")
    else:
        st.error("Uploaded CSV is missing required columns.")
