from fastapi import FastAPI
import pandas as pd
import joblib

from schema import LoanApplication
from utils import create_features

app = FastAPI(
    title="Credit Risk Assessment API",
    version="1.0"
)

model = joblib.load("lightgbm_tuned.pkl")
preprocessor = joblib.load("preprocessor.pkl")


@app.get("/")
def home():
    return {
        "message": "Credit Risk Assessment API is Running"
    }


@app.post("/predict")
def predict(data: LoanApplication):

    df = pd.DataFrame([data.model_dump()])

    df = create_features(df)

    X = preprocessor.transform(df)

    prediction = model.predict(X)[0]

    probability = model.predict_proba(X)[0][1]

    return {
        "prediction": int(prediction),
        "risk": "High Risk" if prediction == 1 else "Low Risk",
        "default_probability": round(float(probability), 4)
    }