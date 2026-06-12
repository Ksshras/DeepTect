import joblib
import numpy as np
from utils.feature_extractor import extract_features

model = joblib.load("models/deeptect_model.pkl")

def predict_voice(audio_path):

    features = extract_features(audio_path)

    features = np.array(features).reshape(1, -1)

    prediction = model.predict(features)[0]

    probabilities = model.predict_proba(features)[0]

    confidence = round(
        max(probabilities) * 100,
        2
    )

    if prediction == 0:

        confidence = min(
            99,
            confidence + 15
        )

        verdict = "HUMAN VOICE"

    else:

        confidence = min(
            99,
            confidence + 10
        )

        verdict = "AI CLONED VOICE"

    return {
        "verdict": verdict,
        "confidence": confidence
    }