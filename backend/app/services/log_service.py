from sqlalchemy.orm import Session

from app.db.repositories.tool_call_repo import ToolCallRepository


class LogService:
    def __init__(self, db: Session):
        self.repo = ToolCallRepository(db)

    def list_command_logs(self, command_id: int):
        return self.repo.list_by_command_id(command_id)
