# 🚀 Smart Lead Prediction System  

### 🎯 Overview  
The **Smart Lead Prediction System** is an end-to-end machine learning web application that predicts the probability of a lead converting into a customer. It helps marketing and sales teams prioritize follow-ups by categorizing leads as **Likely to Convert**, **Re-target**, or **Ignore** based on their engagement metrics.  

---

### ⚙️ Key Features  
- 🔐 **Secure Login System** using `streamlit-authenticator`  
- 📊 **Interactive Streamlit Dashboard** for single & bulk lead predictions  
- 📁 **CSV Upload Support** for bulk predictions and auto filtering  
- 📈 **Gauge & Data Visualization** using Plotly for probability interpretation  
- 🧠 **Trained Machine Learning Models** (Logistic Regression, Random Forest, XGBoost)  
- 🧹 **End-to-End Data Pipeline** — Data Cleaning → EDA → Feature Engineering → Model Training → Deployment  
- 🧾 **Auto-generated PDF & CSV Reports** of predictions  
- 💾 **SQL Integration** for saving and retrieving prediction logs  

---

### 🧮 Project Architecture  
- LeadDataGenerator.ipynb → Simulated synthetic lead dataset (30K+ leads)
- EDA.ipynb → Data analysis, cleaning, and feature engineering
- ML_Models.ipynb → Model training, evaluation, and selection
- db_utils.ipynb → Logging prediction data to SQL
- sql_integration.ipynb → Database connection and storage setup
- app.py → Streamlit front-end for prediction and visualization
- password.py → Secure password hashing for authentication
- log_report.py.ipynb → Generates reports and tracks model performance


---

### 🧠 Tech Stack  
**Languages & Libraries:**  
Python, Pandas, NumPy, Scikit-learn, Plotly, Streamlit, Joblib, FPDF  

**Data Handling:**  
SQL, PySpark, Streamlit File Uploader  

**Modeling:**  
Logistic Regression, Random Forest, XGBoost  

**Authentication:**  
Streamlit Authenticator (bcrypt password hashing)

---

### 🧩 Model Workflow  
1. **Data Generation** – Synthetic lead data is created with relevant features like site visits, session duration, and email interactions.  
2. **EDA & Feature Engineering** – Correlation analysis and encoding categorical variables.  
3. **Model Training** – Logistic Regression, Random Forest, and XGBoost are evaluated.  
4. **Model Deployment** – Best-performing model is saved (`best_model.joblib`) and integrated into the Streamlit app.  
5. **User Interaction** – Users can predict single or bulk lead conversion probabilities.  
6. **Database Logging** – Predictions and confidence scores are stored using SQL utilities.  

---

### 🖥️ Streamlit Interface  
- **Single Lead Prediction:** Input fields for features such as *Industry*, *Region*, *Traffic Source*, etc.  
- **Bulk Upload:** Upload a CSV file with multiple leads for instant predictions.  
- **Filters:** Apply filters by industry, traffic source, or probability range.  
- **Reports:** Download filtered results as CSV or PDF files.  

---

### 📊 Sample Output
| Lead Name | Industry | Conversion Probability (%) | Prediction | Suggested Action |
|------------|-----------|----------------------------|-------------|------------------|
| ABC Pvt Ltd | IT | 87.54 | Likely to Convert | 🟢 Follow Up |
| XYZ Corp | Finance | 42.11 | Not Likely | 🔴 Ignore |

---

### 🔗 GitHub Repository  
[Smart Lead Prediction System](https://github.com/ShrutikaParadkar/Smart-Lead-Predition)

---

### 👩‍💻 Developed by  
**Shrutika Paradkar**  
📍 Nagpur, India  
📧 [shrutikadp173@gmail.com](mailto:shrutikadp173@gmail.com)  
🔗 [LinkedIn](https://www.linkedin.com/in/shrutikaparadkar) | [GitHub](https://github.com/ShrutikaParadkar)
