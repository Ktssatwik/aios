from sqlalchemy.orm import Session

from app.db.models.agent import Agent


class AgentRepository:
    def __init__(self, db: Session):
        self.db = db

    def list_enabled(self) -> list[Agent]:
        return self.db.query(Agent).filter(Agent.is_enabled.is_(True)).all()
