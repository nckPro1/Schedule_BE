from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from database.models import DinhMuc
from schemas.schemas import DinhMucUpdate, DinhMucResponse

router = APIRouter()


@router.get("", response_model=list[DinhMucResponse])
def get_dinh_muc(khoi: str = None, db: Session = Depends(get_db)):
    query = db.query(DinhMuc)
    if khoi:
        query = query.filter(DinhMuc.khoi == khoi)
    return query.all()


@router.put("", response_model=list[DinhMucResponse])
def update_dinh_muc(dm_list: list[DinhMucUpdate], db: Session = Depends(get_db)):
    result = []
    for dm_data in dm_list:
        if dm_data.id:
            dm = db.query(DinhMuc).filter(DinhMuc.id == dm_data.id).first()
            if dm:
                dm.khoi = dm_data.khoi
                dm.mon = dm_data.mon
                dm.so_tiet_tuan = dm_data.so_tiet_tuan
                dm.gioi_han_buoi = dm_data.gioi_han_buoi
            else:
                dm = DinhMuc(**dm_data.model_dump(exclude={"id"}))
                db.add(dm)
        else:
            dm = DinhMuc(**dm_data.model_dump(exclude={"id"}))
            db.add(dm)
        result.append(dm)
    
    db.commit()
    for dm in result:
        db.refresh(dm)
    return result
