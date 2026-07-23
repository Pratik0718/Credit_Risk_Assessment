# 💳 Credit Risk Assessment System

An end-to-end Machine Learning project that predicts whether a loan applicant is likely to default using customer financial and demographic information.

---

# 🚀 Project Overview

Financial institutions face significant losses due to loan defaults. This project builds an intelligent Credit Risk Assessment System that predicts whether a customer is a high-risk or low-risk borrower.

The project demonstrates the complete machine learning lifecycle from raw data preprocessing to deployment with FastAPI.

---

# 🎯 Business Problem

Banks receive thousands of loan applications daily.

Manual credit evaluation is:

- Time-consuming
- Expensive
- Error-prone

This system automates loan risk prediction using Machine Learning.

---

# Dataset

Home Credit Default Risk Dataset

Target Variable

- TARGET = 1 → Customer likely to default
- TARGET = 0 → Customer likely to repay

---

# Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- LightGBM
- FastAPI
- SHAP
- MLflow
- Joblib
- Git
- GitHub

---

# Machine Learning Workflow

1. Data Validation
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Data Preprocessing
6. Handling Class Imbalance using SMOTE
7. Model Training
8. Hyperparameter Tuning
9. SHAP Explainability
10. MLflow Experiment Tracking
11. FastAPI Deployment

---

# Project Structure

```
Credit_Risk_Assessment

│

├── api

│ ├── main.py

│ ├── schema.py

│ └── utils.py

│

├── data

├── models

├── notebooks

├── reports

├── README.md

├── requirements.txt

└── .gitignore

```

---

# Model Used

LightGBM Classifier

Evaluation Metrics

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

---

# API Endpoints

GET /

Returns API status

POST /predict

Predicts loan default probability.

---

# FastAPI

Run

```bash
uvicorn api.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

# Future Improvements

- Docker Deployment
- CI/CD Pipeline
- Cloud Deployment
- Streamlit Dashboard
- Model Monitoring

---

# Author

**Pratik Khetmalis**

LinkedIn

https://linkedin.com/in/pk6959

GitHub

https://github.com/Pratik0718