from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from database.models import GiaoVien
from schemas.schemas import GiaoVienCreate, GiaoVienUpdate, GiaoVienResponse
from services.ma_gv import sinh_ma

router = APIRouter()


@router.get("", response_model=list[GiaoVienResponse])
def get_giao_vien(
    active: bool = None,
    to: str = None,
    search: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(GiaoVien)
    if active is not None:
        query = query.filter(GiaoVien.active == active)
    if to:
        query = query.filter(GiaoVien.to_chuyen_mon == to)
    if search:
        query = query.filter(GiaoVien.ho_ten.ilike(f"%{search}%"))
    return query.all()


@router.get("/{ma_gv}", response_model=GiaoVienResponse)
def get_giao_vien_by_ma(ma_gv: str, db: Session = Depends(get_db)):
    gv = db.query(GiaoVien).filter(GiaoVien.ma_gv == ma_gv).first()
    if not gv:
        raise HTTPException(status_code=404, detail="Không tìm thấy giáo viên")
    return gv


@router.post("", response_model=GiaoVienResponse)
def create_giao_vien(gv_data: GiaoVienCreate, db: Session = Depends(get_db)):
    existing_codes = [gv.ma_gv for gv in db.query(GiaoVien).all()]
    ma_gv = sinh_ma(gv_data.ho_ten, existing_codes)
    
    gv = GiaoVien(ma_gv=ma_gv, **gv_data.model_dump())
    db.add(gv)
    db.commit()
    db.refresh(gv)
    return gv


@router.put("/{ma_gv}", response_model=GiaoVienResponse)
def update_giao_vien(ma_gv: str, gv_data: GiaoVienUpdate, db: Session = Depends(get_db)):
    gv = db.query(GiaoVien).filter(GiaoVien.ma_gv == ma_gv).first()
    if not gv:
        raise HTTPException(status_code=404, detail="Không tìm thấy giáo viên")
    
    for key, value in gv_data.model_dump(exclude_unset=True).items():
        setattr(gv, key, value)
    
    db.commit()
    db.refresh(gv)
    return gv


@router.delete("/{ma_gv}")
def delete_giao_vien(ma_gv: str, db: Session = Depends(get_db)):
    gv = db.query(GiaoVien).filter(GiaoVien.ma_gv == ma_gv).first()
    if not gv:
        raise HTTPException(status_code=404, detail="Không tìm thấy giáo viên")
    
    gv.active = False
    db.commit()
    return {"message": "Đã xóa giáo viên"}
