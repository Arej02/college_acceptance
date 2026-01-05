from fastapi import FastAPI
from schema.schemas import InputSchema,OutputSchema
from model.predict import make_prediction

app=FastAPI()

@app.get("/")
def home():
    return {'message':'Welcome to College Acceptance Predictor'}


@app.post("/predict")
def predict(input:InputSchema)->OutputSchema:
    output=make_prediction(input.model_dump())
    return {"chance_of_admit": float(output)}
    