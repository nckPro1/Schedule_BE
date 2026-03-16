from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db

router = APIRouter()


@router.get("/pdf/gv/{ma_gv}")
def export_pdf_gv(ma_gv: str, db: Session = Depends(get_db)):
    # TODO: Implement PDF export
    return {"message": "Chức năng đang phát triển"}


@router.get("/pdf/lop/{lop}")
def export_pdf_lop(lop: str, db: Session = Depends(get_db)):
    # TODO: Implement PDF export
    return {"message": "Chức năng đang phát triển"}


@router.get("/pdf/to/{to}")
def export_pdf_to(to: str, db: Session = Depends(get_db)):
    # TODO: Implement PDF export
    return {"message": "Chức năng đang phát triển"}


@router.get("/pdf/truong")
def export_pdf_truong(to: str = None, db: Session = Depends(get_db)):
    # TODO: Implement PDF export
    return {"message": "Chức năng đang phát triển"}


@router.get("/excel/gv/{ma_gv}")
def export_excel_gv(ma_gv: str, db: Session = Depends(get_db)):
    # TODO: Implement Excel export
    return {"message": "Chức năng đang phát triển"}


@router.get("/excel/to/{to}")
def export_excel_to(to: str, db: Session = Depends(get_db)):
    # TODO: Implement Excel export
    return {"message": "Chức năng đang phát triển"}


@router.get("/excel/truong")
def export_excel_truong(to: str = None, db: Session = Depends(get_db)):
    # TODO: Implement Excel export
    return {"message": "Chức năng đang phát triển"}


@router.get("/excel/phan-cong")
def export_excel_phan_cong(db: Session = Depends(get_db)):
    # TODO: Implement Excel export
    return {"message": "Chức năng đang phát triển"}
