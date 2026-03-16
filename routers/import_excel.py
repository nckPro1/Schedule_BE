from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from schemas.schemas import ImportPreviewResponse

router = APIRouter()


@router.post("/preview", response_model=ImportPreviewResponse)
async def import_preview(file: UploadFile = File(...)):
    # TODO: Implement Excel parsing
    return ImportPreviewResponse(
        giao_vien=[],
        phan_cong=[],
        dinh_muc=[],
        rang_buoc=[],
        errors=["Chức năng đang phát triển"]
    )


@router.post("/confirm")
def import_confirm(data: dict, db: Session = Depends(get_db)):
    # TODO: Implement import logic
    return {
        "success": True,
        "inserted": 0,
        "updated": 0,
        "skipped": 0
    }
