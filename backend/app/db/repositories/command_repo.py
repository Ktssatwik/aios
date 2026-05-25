from sqlalchemy.orm import Session

from app.db.models.command import Command


class CommandRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, user_id: int, command_text: str, status: str = "received") -> Command:
        command = Command(user_id=user_id, command_text=command_text, status=status)
        self.db.add(command)
        self.db.commit()
        self.db.refresh(command)
        return command

    def get_by_id(self, command_id: int) -> Command | None:
        return self.db.query(Command).filter(Command.id == command_id).first()

    def list_all(self) -> list[Command]:
        return self.db.query(Command).order_by(Command.created_at.desc()).all()
