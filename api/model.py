import pandas as pd
import joblib
from api.config import MODEL_PATH

model = None


def get_model():
    global model

    if model is None:
        model = joblib.load(MODEL_PATH)

    return model

# Generate a prediction from the trained model.

def predict_default(data):
    model = get_model()

    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    return {
        "prediction": int(prediction),
        "default_probability": round(float(probability), 4)
    }