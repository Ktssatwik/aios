from sqlalchemy.orm import Session

from app.db.repositories.agent_repo import AgentRepository


class AgentService:
    def __init__(self, db: Session):
        self.repo = AgentRepository(db)

    def list_enabled_agents(self):
        return self.repo.list_enabled()
