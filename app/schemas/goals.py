from typing import Optional
from pydantic import BaseModel, Field

class GoalsCreate(BaseModel):
    model_config = {"from_attributes": True}
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)

class GoalsUpdate(BaseModel):
    model_config = {"from_attributes": True}
    title: str = Field(min_length=1, default=None)
    description: str = Field(min_length=1, default=None)

class GoalsResponse(BaseModel):
    id: int
    title: Optional[str] = None
    description: Optional[str] = None

    class Config:
        from_attributes = True