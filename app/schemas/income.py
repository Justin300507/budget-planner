from pydantic import BaseModel, Field
from typing import List, Optional

class IncomeCreate(BaseModel):
    model_config = {"from_attributes": True}
    source_name: str = Field(min_length=1)
    amount: float = Field(...)

class IncomeUpdate(BaseModel):
    model_config = {"from_attributes": True}
    source_name: Optional[str] = Field(None, min_length=1)
    amount: Optional[float] = None

class IncomeResponse(BaseModel):
    id: int
    source_name: Optional[str] = None
    amount: Optional[float] = None
    expenses: List[dict] = []  # Assuming expenses are represented as a list of dictionaries

    class Config:
        from_attributes = True