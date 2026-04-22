from pydantic import BaseModel
from typing import Any, List, Dict

class AskRequest(BaseModel):
    question: str

class AgentSQLResponse(BaseModel):
    sql: str
    explanation: str
    confidence: float

class AskResponse(BaseModel):
    question: str
    sql: str
    explanation: str
    confidence: float
    row_count: int
    columns: List[str]
    rows: List[Dict[str, Any]]
    summary: str