from ..models.user import User

def require_admin(user: User):
    if user.role != "admin":
        raise PermissionError