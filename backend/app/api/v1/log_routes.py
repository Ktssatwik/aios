from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.log import ToolCallResponse
from app.services.log_service import LogService

router = APIRouter(prefix="/logs", tags=["logs"])


@router.get("/{command_id}", response_model=list[ToolCallResponse])
def get_command_logs(command_id: int, db: Session = Depends(get_db)):
    service = LogService(db)
    return service.list_command_logs(command_id)
