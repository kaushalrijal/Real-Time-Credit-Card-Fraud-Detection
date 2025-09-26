
from functools import lru_cache
from pathlib import Path
import joblib
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "models" / "dummy_iris_classifier.pkl"
TARGET_NAMES = ['setosa', 'versicolor', 'virginica']

@lru_cache
def load_model():
    if MODEL_PATH.exists:
        return joblib.load(MODEL_PATH)
    else:
        return None

def predict_model(payload):
    model = load_model()
    if model:
        sample = np.array([[payload["sepal_length"], payload["sepal_width"], payload["petal_length"], payload["petal_width"]]])
        prediction = TARGET_NAMES[model.predict(sample)[0]]
        confidence = max(model.predict_proba(sample)[0])
        return {"prediction" : prediction, "confidence_score" : confidence}
    else:
        return None