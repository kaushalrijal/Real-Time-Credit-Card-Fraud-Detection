from pathlib import Path
import shap
import joblib
shap.initjs()

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "models" / "fraud_model_SMOTE.joblib"
EXPLAINER_PATH = BASE_DIR.parent / "models" / "shap_explainer.joblib"

model = joblib.load(MODEL_PATH)

def get_explainer():
    # try load cached explainer
    if EXPLAINER_PATH.exists():
        try:
            expl = joblib.load(EXPLAINER_PATH)
            return expl
        except Exception as e:
            print("Failed loading saved explainer:", e)

    # fallback: create and then save for next time
    expl = shap.Explainer(model) 
    try:
        joblib.dump(expl, EXPLAINER_PATH)
    except Exception as e:
        print("Failed saving explainer (okay to continue):", e)
    return expl

explainer = get_explainer()
def shap_explain(payload):
    shap_values = explainer(payload)
    return shap_values[0].values.tolist()