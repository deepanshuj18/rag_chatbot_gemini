from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List

from ..schemas.ingest import IngestResponse
from ..services.ingest_service import IngestService


router = APIRouter()


@router.post("/", response_model=IngestResponse)
async def ingest(files: List[UploadFile] = File(...)):
    try:
        service = IngestService()
        result = await service.ingest_files(files)
        return result
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc)) from exc


