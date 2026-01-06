import joblib
import numpy as np
from pathlib import Path
from typing import List

def load_model():
    model_path = Path(__file__).parent / "model.joblib"
    data=joblib.load(model_path)
    return data


def make_prediction(input:dict)->float:

    features=np.array([[
        input['gre_score'],
        input['toefl_score'],
        input['university_rating'],
        input['sop'],
        input['lor'],
        input['cgpa'],
        input['research'],
    ]])

    data=load_model()

    return data.predict(features)[0]

def make_batch_predictions(input:List[dict]):

    features=np.array([[
        x['gre_score'],
        x['toefl_score'],
        x['university_rating'],
        x['sop'],
        x['lor'],
        x['cgpa'],
        x['research'],
    ]for x in input]
    )

    data=load_model()

    return data.predict(features)
