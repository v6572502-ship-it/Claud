from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ModelOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    generation: str | None
    start_year: int | None
    end_year: int | None


class PartOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    oem_number: str
    brand: str | None
    priority: int


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    seller_id: int
    price: float | None
    currency: str
    availability: bool


class ContentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    status: str
    data_json: dict | None
    created_at: datetime
    updated_at: datetime
