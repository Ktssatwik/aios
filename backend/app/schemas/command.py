from datetime import datetime

from pydantic import BaseModel


class CommandCreate(BaseModel):
    user_id: int
    command_text: str


class CommandResponse(BaseModel):
    id: int
    user_id: int
    agent_id: int | None
    command_text: str
    status: str
    result_summary: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
