from dataclasses import dataclass
from datetime import datetime
from typing import Any
from uuid import UUID

@dataclass
class ChatSession:
    session_id: UUID
    client_id: int
    user_id: int
    warehouse_id: int | None
    created_at: datetime
    last_active: datetime

@dataclass
class QueryLog:
    session_id: UUID
    client_id: int
    user_id: int
    warehouse_id: int | None
    question: str
    generated_sql: str | None = None
    answer: str | None = None
    result_data: dict[str, Any] | None = None
    status: str = "success"
    error: str | None = None
    row_count: int | None = None
    latency_ms: int | None = None