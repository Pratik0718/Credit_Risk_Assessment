# 💳 Credit Risk Assessment System

An End-to-End Machine Learning project that predicts whether a customer is likely to default on a loan using the Home Credit Default Risk dataset.

This project demonstrates the complete Machine Learning lifecycle, including data preprocessing, feature engineering, model training, explainability, experiment tracking, and API deployment.

---

# 🚀 Project Overview

Financial institutions need to assess the creditworthiness of loan applicants before approving loans. This project uses Machine Learning to predict customer default risk, helping banks make data-driven lending decisions.

---

# 🎯 Business Problem

Banks face significant financial losses due to loan defaults. By predicting high-risk customers before loan approval, financial institutions can:

- Reduce bad loans
- Improve loan approval decisions
- Minimize financial risk
- Increase customer retention

---

# 📂 Dataset

**Dataset:** Home Credit Default Risk

- 307,511 loan applications
- 122 customer-related features
- Binary target variable (`TARGET`)
  - `0` → Customer will repay the loan
  - `1` → Customer is likely to default

Dataset Source:
https://www.kaggle.com/competitions/home-credit-default-risk

---

# 🛠️ Tech Stack

### Programming

- Python

### Data Analysis

- Pandas
- NumPy

### Visualization

- Matplotlib
- Plotly

### Machine Learning

- Scikit-learn
- LightGBM
- XGBoost

### Explainable AI

- SHAP

### Experiment Tracking

- MLflow

### API Deployment

- FastAPI

---

# 📌 Project Workflow

```
Business Problem
        │
        ▼
Data Validation
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Engineering
        │
        ▼
Preprocessing Pipeline
        │
        ▼
Model Training
        │
        ▼
Hyperparameter Tuning
        │
        ▼
SHAP Explainability
        │
        ▼
MLflow Tracking
        │
        ▼
FastAPI Deployment
```

---

# 📁 Project Structure

```
Credit_Risk_Assessment/
│
├── api/
│   ├── main.py
│   ├── schema.py
│   └── utils.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── lightgbm_tuned.pkl
│   └── preprocessor.pkl
│
├── notebooks/
│
├── mlruns/
│
├── README.md
├── requirements.txt
└── LICENSE
```

---

# 📊 Machine Learning Pipeline

### Data Validation

- Missing value analysis
- Duplicate detection
- Data type validation

### Data Cleaning

- Missing value imputation
- Feature selection
- Outlier handling

### Exploratory Data Analysis

- Target distribution
- Numerical analysis
- Categorical analysis
- Correlation analysis

### Feature Engineering

Created custom business features including:

- Age
- Employment Years
- Credit-to-Income Ratio
- Annuity-to-Income Ratio
- Goods Price Ratio
- Income Per Child
- Credit Per Family Member

---

# 🤖 Models Trained

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost
- LightGBM

Best performing model:

✅ LightGBM

---

# 📈 Model Evaluation

Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score

Hyperparameter tuning performed using **RandomizedSearchCV**.

---

# 🔍 Explainable AI

SHAP (SHapley Additive Explanations) was used to:

- Explain model predictions
- Identify important features
- Improve model transparency

---

# 📊 MLflow

MLflow was used for:

- Experiment tracking
- Hyperparameter logging
- Metric logging
- Model versioning

---

# 🌐 FastAPI

Developed a REST API for real-time credit risk prediction.

Endpoints:

```
GET /
```

```
POST /predict
```

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Credit_Risk_Assessment.git
```

Move into the project folder:

```bash
cd Credit_Risk_Assessment
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run FastAPI

```bash
uvicorn api.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

# 📌 Future Improvements

- Docker containerization
- PostgreSQL integration
- CI/CD pipeline
- Cloud deployment (Render/Azure/AWS)
- Model monitoring
- Automated retraining

---

# 👨‍💻 Author

**Pratik Khetmalis**

LinkedIn:
https://www.linkedin.com/in/pk6959

GitHub:
https://github.com/Pratik0718

---

# ⭐ If you found this project helpful, consider giving it a Star!