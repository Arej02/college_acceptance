from fastapi import FastAPI
from schema.schemas import InputSchema,OutputSchema
from model.predict import make_prediction,make_batch_predictions
from typing import List

app=FastAPI()

@app.get("/")
def home():
    return {'message':'Welcome to College Acceptance Predictor'}


@app.post("/predict")
def predict(input:InputSchema)->OutputSchema:
    output=make_prediction(input.model_dump())
    return {"chance_of_admit": float(output)}


@app.post("/batch_prediction")
def predict(input:List[InputSchema]):
    outputs=make_batch_predictions([x.model_dump() for x in input])
    return [OutputSchema(chance_of_admit=round(output,2)) for output in outputs]
    