from pydantic import BaseModel


class IngestResponse(BaseModel):
    ingested_chunks: int
    status: str


