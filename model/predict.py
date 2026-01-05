import joblib
import numpy as np
from pathlib import Path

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
