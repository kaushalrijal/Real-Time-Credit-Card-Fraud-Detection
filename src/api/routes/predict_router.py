from typing import Dict
from fastapi import APIRouter
from fastapi.responses import JSONResponse

# from src.api.schemas.predict_schema import TransactionModel
from src.api.services.model_service import predict_model

router = APIRouter()


@router.post("/predict")
async def predict_fraud(payload:Dict):
    """Route to predict result using ML model."""
    # print(payload)

    result = predict_model(payload)
    print(f"Result {result}")
    # return JSONResponse(status_code=200, content="hehe")
    if result:
    # response_model = PredictResponse(**result)
        return JSONResponse(status_code=200, content=result)
    else:
        return JSONResponse(status_code=200, content={"message":"Api is working but no model found"})

