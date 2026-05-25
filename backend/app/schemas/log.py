from datetime import datetime

from pydantic import BaseModel


class ToolCallResponse(BaseModel):
    id: int
    command_id: int
    agent_id: int | None
    tool_name: str
    input_payload: str | None
    output_payload: str | None
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}
