from sqlalchemy.orm import Session

from app.db.models.permission import Permission


class PermissionRepository:
    def __init__(self, db: Session):
        self.db = db

    def is_allowed(self, user_id: int, permission_key: str) -> bool:
        permission = (
            self.db.query(Permission)
            .filter(Permission.user_id == user_id, Permission.permission_key == permission_key)
            .first()
        )
        return bool(permission and permission.is_allowed)
