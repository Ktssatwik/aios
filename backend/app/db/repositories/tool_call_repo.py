from sqlalchemy.orm import Session

from app.db.models.tool_call import ToolCall


class ToolCallRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        command_id: int,
        tool_name: str,
        status: str = "started",
        agent_id: int | None = None,
        input_payload: str | None = None,
        output_payload: str | None = None,
    ) -> ToolCall:
        tool_call = ToolCall(
            command_id=command_id,
            agent_id=agent_id,
            tool_name=tool_name,
            status=status,
            input_payload=input_payload,
            output_payload=output_payload,
        )
        self.db.add(tool_call)
        self.db.commit()
        self.db.refresh(tool_call)
        return tool_call

    def list_by_command_id(self, command_id: int) -> list[ToolCall]:
        return self.db.query(ToolCall).filter(ToolCall.command_id == command_id).all()
