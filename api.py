from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("placement_model.joblib")

@app.get("/")
def home():
    return {
        "message": "Student Placement Prediction API Running"
    }

@app.post("/predict")
def predict(data: dict):

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    result = "Placed" if prediction == 1 else "Not Placed"

    return {
        "prediction": result
    }