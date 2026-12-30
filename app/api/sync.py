from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.processing.ingest import ingest_drive_folder

router = APIRouter()


class SyncRequest(BaseModel):
    folder_id: str
    chunk_size: int = 1000
    overlap: int = 200


@router.post("/sync-drive")
def sync_drive(request: SyncRequest):

    if not request.folder_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Google Drive folder ID cannot be empty."
        )

    if request.chunk_size <= 0:
        raise HTTPException(
            status_code=400,
            detail="Chunk size must be greater than zero."
        )

    if request.overlap < 0 or request.overlap >= request.chunk_size:
        raise HTTPException(
            status_code=400,
            detail="Overlap must be non-negative and smaller than chunk size."
        )

    try:
        result = ingest_drive_folder(
            folder_id=request.folder_id,
            chunk_size=request.chunk_size,
            overlap=request.overlap
        )

        return {
            "message": "Google Drive folder synced successfully.",
            "statistics": result
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
