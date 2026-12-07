from datetime import datetime
from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=240)
    description: str = Field(default="", max_length=10000)
    risk_level: str = Field(default="low", pattern="^(low|medium|high|critical)$")

class TaskRead(BaseModel):
    id: int
    title: str
    description: str
    status: str
    approval_required: bool
    created_at: datetime
    model_config = {"from_attributes": True}
