from pydantic import BaseModel
from typing import Optional

class LogCreate(BaseModel):
    level: str
    message: str
    service: Optional[str] = None
    timestamp: int


class LogResponse(BaseModel):
    id: int
    level: str
    message: str
    service: Optional[str]
    timestamp: int