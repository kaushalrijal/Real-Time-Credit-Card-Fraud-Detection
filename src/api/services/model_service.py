
from functools import lru_cache
from pathlib import Path
import joblib
import pandas as pd
from feature_engineering import Feature_Engineering
from src.api.services.shap_service import shap_explain

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "models" / "fraud_model_SMOTE.joblib"
FE_MODEL_PATH = BASE_DIR.parent / "models" / "feature_engineering.pkl"


@lru_cache
def load_model():
    if MODEL_PATH.exists:
        return joblib.load(MODEL_PATH)
    else:
        return None

@lru_cache
def load_fe_model():
    if FE_MODEL_PATH.exists:
        return joblib.load(FE_MODEL_PATH)
    else:
        return None

def predict_model(payload):
    fe = load_fe_model()
    model = load_model()

    if model and fe:
        sample = pd.DataFrame([payload])
        # print(sample)
        sample_1, _ = fe.transform(sample)
        result = model.predict(sample_1)[0]
        shap_values_1 = shap_explain(sample_1)
        shap_values = dict(zip(sample_1.columns, shap_values_1))
        # confidence = model.predict_proba(sample)[0]
        return {"prediction_score" : result, "isFraud": 1 if result > 0.5 else 0, "shap_values":shap_values}
    else:
        return None