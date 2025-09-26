from fastapi import APIRouter
from fastapi.responses import JSONResponse
from src.api.schemas.predict_schema import PredictRequest, PredictResponse
from src.api.services.model_service import predict_model

router = APIRouter()

@router.post("/predict")
async def predict_iris(payload: PredictRequest):
    """Route to predict result using ML model. Currently using Dummy Iris RF classifier"""
    result = predict_model(payload.model_dump())
    if result:
        response_model = PredictResponse(**result)
        return JSONResponse(status_code=200, content=response_model.model_dump())
    else:
        return JSONResponse(status_code=200, content={"message":"Api is working but no model found"})
