from dataclasses import dataclass
from datetime import datetime

@dataclass(slots=True)
class ChatSession:
    id: int
    title: str
    created_at: datetime
    updated_at: datetime

@dataclass(slots=True)
class ChatMessage:
    id: int
    session_id: int
    role: str
    content: str
    timestamp: datetime
