from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from database.models import PhanCong
from schemas.schemas import PhanCongCreate, PhanCongUpdate, PhanCongResponse

router = APIRouter()


@router.get("", response_model=list[PhanCongResponse])
def get_phan_cong(
    ma_gv: str = None,
    lop: str = None,
    mon: str = None,
    to: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(PhanCong)
    if ma_gv:
        query = query.filter(PhanCong.ma_gv == ma_gv)
    if lop:
        query = query.filter(PhanCong.lop == lop)
    if mon:
        query = query.filter(PhanCong.mon == mon)
    return query.all()


@router.get("/{ma_gv}", response_model=list[PhanCongResponse])
def get_phan_cong_by_gv(ma_gv: str, db: Session = Depends(get_db)):
    return db.query(PhanCong).filter(PhanCong.ma_gv == ma_gv).all()


@router.post("", response_model=PhanCongResponse)
def create_phan_cong(pc_data: PhanCongCreate, db: Session = Depends(get_db)):
    pc = PhanCong(**pc_data.model_dump())
    db.add(pc)
    db.commit()
    db.refresh(pc)
    return pc


@router.put("/{id}", response_model=PhanCongResponse)
def update_phan_cong(id: int, pc_data: PhanCongUpdate, db: Session = Depends(get_db)):
    pc = db.query(PhanCong).filter(PhanCong.id == id).first()
    if not pc:
        raise HTTPException(status_code=404, detail="Không tìm thấy phân công")
    
    for key, value in pc_data.model_dump(exclude_unset=True).items():
        setattr(pc, key, value)
    
    db.commit()
    db.refresh(pc)
    return pc


@router.delete("/{id}")
def delete_phan_cong(id: int, db: Session = Depends(get_db)):
    pc = db.query(PhanCong).filter(PhanCong.id == id).first()
    if not pc:
        raise HTTPException(status_code=404, detail="Không tìm thấy phân công")
    
    db.delete(pc)
    db.commit()
    return {"message": "Đã xóa phân công"}
