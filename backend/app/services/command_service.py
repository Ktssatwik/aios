from sqlalchemy.orm import Session

from app.db.models.command import Command
from app.db.repositories.command_repo import CommandRepository


class CommandService:
    def __init__(self, db: Session):
        self.repo = CommandRepository(db)

    def create_command(self, user_id: int, command_text: str) -> Command:
        return self.repo.create(user_id=user_id, command_text=command_text)

    def list_commands(self) -> list[Command]:
        return self.repo.list_all()

    def get_command(self, command_id: int) -> Command | None:
        return self.repo.get_by_id(command_id)
