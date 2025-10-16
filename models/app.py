import streamlit as st
import pandas as pd
import joblib

# Load saved model and encoders
model = joblib.load('best_model.joblib')
label_encoders = joblib.load('label_encoders.joblib')

st.title("🎯 Lead Conversion Predictor")
st.write("Fill in lead details below:")

# Input form
name = st.text_input("Lead Name")
company_size = st.selectbox("Company Size", ['Small', 'Medium', 'Large'])
industry = st.selectbox("Industry", ['Tech', 'Finance', 'Healthcare', 'Education'])
region = st.selectbox("Region", ['North', 'South', 'East', 'West'])
traffic_source = st.selectbox("Traffic Source", ['Email', 'Ad', 'Webinar', 'Organic'])
site_visits = st.slider("Number of Site Visits", 0, 20, 5)
avg_session_duration = st.slider("Avg. Session Duration (minutes)", 0.0, 30.0, 5.0)
emails_opened = st.slider("Emails Opened", 0, 10, 2)
demo_requested = st.radio("Demo Requested?", [0, 1])

# When button is clicked
if st.button("Predict Conversion"):
    # Create DataFrame for input
    input_data = pd.DataFrame([{
        'company_size': company_size,
        'industry': industry,
        'region': region,
        'traffic_source': traffic_source,
        'site_visits': site_visits,
        'avg_session_duration': avg_session_duration,
        'emails_opened': emails_opened,
        'demo_requested': demo_requested
    }])

    # Apply label encoding
    for col in ['company_size', 'industry', 'region', 'traffic_source']:
        encoder = label_encoders[col]
        input_data[col] = encoder.transform(input_data[col])

    # Predict
    prediction = model.predict(input_data)[0]
    result = "✅ Likely to Convert" if prediction == 1 else "❌ Not Likely to Convert"

    st.subheader("Prediction Result:")
    st.success(result)
