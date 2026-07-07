from pydantic import BaseModel, ConfigDict, Field

class TaskBase(BaseModel):
    title: str
    description: str | None = None

class TaskCreate(TaskBase):
    title: str = Field(..., min_length = 3, max_length = 100)
    description: str | None = None 
    user_id: int

class TaskResponse(TaskBase):
    id: int
    title: str
    description: str | None
    is_completed: bool
    user_id: int

    model_config = ConfigDict(from_attributes=True)

class TaskDelete(TaskBase):
    id: int