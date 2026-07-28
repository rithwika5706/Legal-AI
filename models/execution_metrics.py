from pydantic import BaseModel


class ExecutionMetrics(BaseModel):
    agent: str = ""
    duration: float = 0.0
    success: bool = False
    error: str | None = None