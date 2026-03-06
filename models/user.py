from enum import Enum
from pydantic import BaseModel

class Role(str, Enum):
    VIEWER = "viewer"
    ADMIN = "admin"

class User(BaseModel):
    username: str
    role: Role