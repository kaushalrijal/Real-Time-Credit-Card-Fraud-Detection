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


