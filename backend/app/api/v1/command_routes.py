from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.command import CommandCreate, CommandResponse
from app.services.command_service import CommandService

router = APIRouter(prefix="/commands", tags=["commands"])


@router.post("", response_model=CommandResponse)
def create_command(payload: CommandCreate, db: Session = Depends(get_db)):
    service = CommandService(db)
    return service.create_command(user_id=payload.user_id, command_text=payload.command_text)


@router.get("", response_model=list[CommandResponse])
def list_commands(db: Session = Depends(get_db)):
    service = CommandService(db)
    return service.list_commands()


@router.get("/{command_id}", response_model=CommandResponse)
def get_command(command_id: int, db: Session = Depends(get_db)):
    service = CommandService(db)
    command = service.get_command(command_id)
    if not command:
        raise HTTPException(status_code=404, detail="Command not found")
    return command
