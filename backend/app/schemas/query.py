from typing import List, Optional
from pydantic import BaseModel


class QueryRequest(BaseModel):
    user_id: str
    query: str
    domain_preference: Optional[str] = None  # NEC | Wattmonk | general


class SourceItem(BaseModel):
    source: str
    doc_title: str | None = None
    page: int | None = None
    text_excerpt: str | None = None
    score: float | None = None


class QueryResponse(BaseModel):
    answer: str
    sources: List[SourceItem]
    confidence: float
    followups: List[str]


