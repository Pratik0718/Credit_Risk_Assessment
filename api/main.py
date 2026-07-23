from fastapi import FastAPI
import pandas as pd
import joblib

from schema import LoanApplication
from utils import create_features

app = FastAPI(
    title="Credit Risk Assessment API",
    description="Predicts loan default risk using a trained LightGBM model.",
    version="1.0"
)

# Load model and preprocessor
model = joblib.load("../models/lightgbm_tuned.pkl")
preprocessor = joblib.load("../models/preprocessor.pkl")


@app.get("/")
def home():
    return {
        "message": "Credit Risk Assessment API is Running Successfully"
    }


@app.post("/predict")
def predict(data: LoanApplication):

    df = pd.DataFrame([data.model_dump()])

    df = create_features(df)

    X = preprocessor.transform(df)

    prediction = model.predict(X)[0]

    probability = model.predict_proba(X)[0][1]

    return {
        "Prediction": int(prediction),
        "Risk": "High Risk" if prediction == 1 else "Low Risk",
        "Default Probability": round(float(probability), 4)
    }