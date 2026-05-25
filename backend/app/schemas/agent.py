from datetime import datetime

from pydantic import BaseModel


class AgentResponse(BaseModel):
    id: int
    name: str
    description: str
    is_enabled: bool
    created_at: datetime

    model_config = {"from_attributes": True}
