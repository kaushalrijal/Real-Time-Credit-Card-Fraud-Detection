from typing import Dict, Any
from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse

from openai import OpenAI

# from src.api.schemas.predict_schema import TransactionModel
from src.api.services.model_service import predict_model
# from src.api.services.llm_service import explain_with_llm
from src.api.services.notification_service import enqueue_fraud_alert


router = APIRouter()

@router.post("/predict")
async def predict_fraud(payload:Dict):
    """Route to predict result using ML model."""
    # print(payload)
    result = predict_model(payload)
    print(f"Result {result}")
    # return JSONResponse(status_code=200, content="hehe")
    if result:
        try:
            if int(result.get("isFraud", 0)) == 1:
                print("Enqueuing fraud alert...")
                job = enqueue_fraud_alert(
                    transaction=payload,
                    prediction_score=float(result.get("prediction_score", 0.0)),
                    shap_values=result.get("shap_values", {}),
                )
                result["alert_job_id"] = job.id
                print(f"Enqueued fraud alert job_id={job.id}")
            else:
                print("Not fraud → not enqueuing.")
        except Exception as e:
            result["alert_enqueue_error"] = str(e)
        
        return JSONResponse(status_code=200, content=result)
    else:
        return JSONResponse(status_code=200, content={"message":"Api is working but no model found"})

# @router.post("/predict")
# async def predict(payload: Dict[str, Any]):
#     """
#     Expect payload to be either:
#       - a dict of feature_name -> value   (single-row prediction)
#       - or {"features": [[...]], "feature_names": [...]]} depending on your existing implementation.
#     This wrapper tries to support the common dict-of-features case.
#     """
#     # call your existing prediction function (adapt if your signature differs)
#     print("BEFORE PREDICT MODEL")
#     try:
#         result = predict_model(payload)  # must return dict with keys 'prediction' and 'shap_values'
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

#     # Prepare feature names & raw values
#     feature_names = []
#     raw_values = None
#     if isinstance(payload, dict) and "features" not in payload and "feature_names" not in payload:
#         # assume payload is a single-row dict of feature_name -> value
#         feature_names = list(payload.keys())
#         raw_values = payload
#     else:
#         feature_names = payload.get("feature_names") or []
#         # If payload includes 'features' as a 2D list, take first row as raw_values
#         features = payload.get("features")
#         if features and isinstance(features, list) and len(features) and feature_names and len(feature_names) == len(features[0]):
#             raw_values = dict(zip(feature_names, features[0]))

#     # call LLM; safe-guard errors so predict still returns
#     explanation = None
#     try:
#         explanation = explain_with_llm(
#             prediction=float(result.get("prediction")),
#             shap_values=list(result.get("shap_values", [])),
#             feature_names=feature_names or [f"f{i}" for i in range(len(result.get("shap_values", [])))],
#             raw_values=raw_values,
#             top_k=5,
#             model_desc="credit card fraud classifier"
#         )

#         print('EXPLANATION TEXT FROM LLM:\n', explanation)
        
#     except Exception as e:
#         # do not fail prediction if LLM call fails; include error info
#         explanation = {"error": "llm_failed", "detail": str(e)}

#     # attach explanation
#     result["explanation"] = explanation
#     return result



