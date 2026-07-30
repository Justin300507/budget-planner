from pydantic import BaseModel, Field
from typing import Optional

class ExpensesCreate(BaseModel):
    model_config = {"from_attributes": True}
    category_name: str = Field(min_length=1)
    budgeted_amount: float

class ExpensesUpdate(BaseModel):
    model_config = {"from_attributes": True}
    category_name: Optional[str] = Field(default=None, min_length=1)
    budgeted_amount: Optional[float] = None

class ExpensesResponse(BaseModel):
    id: int
    category_name: Optional[str] = None
    budgeted_amount: Optional[float] = None

    class Config:
        from_attributes = True