from pydantic import BaseModel, Field, ConfigDict
from typing import List


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)


class ProductCreateRequest(BaseModel):
    products: List[ProductCreate]


class ProductResponse(BaseModel):
    name: str
    price: float

    model_config = ConfigDict(from_attributes=True)
