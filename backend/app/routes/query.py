from fastapi import APIRouter, HTTPException

from ..schemas.query import QueryRequest, QueryResponse
from ..services.query_service import QueryService


router = APIRouter()


@router.post("/", response_model=QueryResponse)
async def query(payload: QueryRequest):
    try:
        service = QueryService()
        result = await service.answer_query(payload)
        return result
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc)) from exc


