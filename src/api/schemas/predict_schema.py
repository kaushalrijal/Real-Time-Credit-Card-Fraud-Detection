from typing import Annotated, Literal
from pydantic import BaseModel, Field

# Iris Prediction as dummy model
class PredictRequest(BaseModel):
    sepal_length: Annotated[float, Field(..., gt=0, description="Sepal length of flower", examples=[1.2])]
    sepal_width: Annotated[float, Field(..., gt=0, description="Sepal width of flower", examples=[1.2])]
    petal_length: Annotated[float, Field(..., gt=0, description="Petal length of flower", examples=[1.2])]
    petal_width: Annotated[float, Field(..., gt=0, description="Petal width of flower", examples=[1.2])]

class PredictResponse(BaseModel):
    prediction: Annotated[Literal['setosa', 'virginica', 'versicolor'], Field(..., description="Classified class")]
    confidence_score: Annotated[float, Field(..., description="Confidence score")]