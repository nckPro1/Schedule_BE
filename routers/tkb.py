from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from database.models import TKBSlot, GiaoVien, PhanCong, RangBuoc
from schemas.schemas import (
    TKBSlotCreate, TKBSlotUpdate, TKBSlotResponse,
    SlotSwapRequest, TKBSummary, CanhBao
)
from services.validator import check_slot_change
import uuid

router = APIRouter()


@router.get("", response_model=list[TKBSlotResponse])
def get_tkb(
    ma_gv: str = None,
    lop: str = None,
    thu: int = None,
    to: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(TKBSlot)
    if ma_gv:
        query = query.filter(TKBSlot.ma_gv == ma_gv)
    if lop:
        query = query.filter(TKBSlot.lop == lop)
    if thu:
        query = query.filter(TKBSlot.thu == thu)
    return query.all()


@router.get("/gv/{ma_gv}", response_model=list[TKBSlotResponse])
def get_tkb_by_gv(ma_gv: str, db: Session = Depends(get_db)):
    return db.query(TKBSlot).filter(TKBSlot.ma_gv == ma_gv).all()


@router.get("/summary", response_model=TKBSummary)
def get_tkb_summary(db: Session = Depends(get_db)):
    so_gv = db.query(GiaoVien).filter(GiaoVien.active == True).count()
    so_lop = len(set(pc.lop for pc in db.query(PhanCong).all()))
    rb_list = db.query(RangBuoc).filter(RangBuoc.active == True).all()
    so_rang_buoc_hard = sum(1 for rb in rb_list if rb.loai == "hard")
    so_rang_buoc_soft = sum(1 for rb in rb_list if rb.loai == "soft")
    so_phan_cong = db.query(PhanCong).count()
    
    return TKBSummary(
        so_gv=so_gv,
        so_lop=so_lop,
        so_rang_buoc_hard=so_rang_buoc_hard,
        so_rang_buoc_soft=so_rang_buoc_soft,
        so_phan_cong=so_phan_cong
    )


@router.get("/validate", response_model=list[CanhBao])
def validate_tkb(db: Session = Depends(get_db)):
    # TODO: Implement validation logic
    return []


@router.post("/generate")
def generate_tkb(db: Session = Depends(get_db)):
    job_id = str(uuid.uuid4())
    # TODO: Start background solver task
    return {"job_id": job_id}


@router.get("/status/{job_id}")
def get_job_status(job_id: str, db: Session = Depends(get_db)):
    # TODO: Get job status from DB
    return {"status": "running", "progress": 0, "log": []}


@router.delete("")
def delete_all_tkb(db: Session = Depends(get_db)):
    db.query(TKBSlot).delete()
    db.commit()
    return {"message": "Đã xóa toàn bộ TKB"}


@router.post("/slot")
def create_slot(slot_data: TKBSlotCreate, db: Session = Depends(get_db)):
    all_slots = db.query(TKBSlot).all()
    canh_bao = check_slot_change(
        slot_data.thu, slot_data.buoi, slot_data.tiet,
        slot_data.ma_gv, slot_data.lop, slot_data.mon,
        all_slots
    )
    
    # Check hard constraints
    if any(cb.loai == "hard" for cb in canh_bao):
        raise HTTPException(status_code=422, detail={"canh_bao": [cb.model_dump() for cb in canh_bao]})
    
    slot = TKBSlot(**slot_data.model_dump())
    db.add(slot)
    db.commit()
    db.refresh(slot)
    
    return {"slot": slot, "canh_bao": [cb.model_dump() for cb in canh_bao]}


@router.put("/slot/{id}")
def update_slot(id: int, slot_data: TKBSlotUpdate, db: Session = Depends(get_db)):
    slot = db.query(TKBSlot).filter(TKBSlot.id == id).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Không tìm thấy slot")
    
    # Get updated values
    new_thu = slot_data.thu if slot_data.thu else slot.thu
    new_buoi = slot_data.buoi if slot_data.buoi else slot.buoi
    new_tiet = slot_data.tiet if slot_data.tiet else slot.tiet
    new_lop = slot_data.lop if slot_data.lop else slot.lop
    new_mon = slot_data.mon if slot_data.mon else slot.mon
    
    all_slots = db.query(TKBSlot).all()
    canh_bao = check_slot_change(
        new_thu, new_buoi, new_tiet,
        slot.ma_gv, new_lop, new_mon,
        all_slots, exclude_slot_id=id
    )
    
    if any(cb.loai == "hard" for cb in canh_bao):
        raise HTTPException(status_code=422, detail={"canh_bao": [cb.model_dump() for cb in canh_bao]})
    
    for key, value in slot_data.model_dump(exclude_unset=True).items():
        setattr(slot, key, value)
    
    db.commit()
    db.refresh(slot)
    
    return {"slot": slot, "canh_bao": [cb.model_dump() for cb in canh_bao]}


@router.delete("/slot/{id}")
def delete_slot(id: int, db: Session = Depends(get_db)):
    slot = db.query(TKBSlot).filter(TKBSlot.id == id).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Không tìm thấy slot")
    
    db.delete(slot)
    db.commit()
    return {"message": "Đã xóa slot"}


@router.post("/slot/swap")
def swap_slots(swap_data: SlotSwapRequest, db: Session = Depends(get_db)):
    slot_a = db.query(TKBSlot).filter(TKBSlot.id == swap_data.slot_a_id).first()
    slot_b = db.query(TKBSlot).filter(TKBSlot.id == swap_data.slot_b_id).first()
    
    if not slot_a or not slot_b:
        raise HTTPException(status_code=404, detail="Không tìm thấy slot")
    
    # Swap positions
    slot_a.thu, slot_b.thu = slot_b.thu, slot_a.thu
    slot_a.buoi, slot_b.buoi = slot_b.buoi, slot_a.buoi
    slot_a.tiet, slot_b.tiet = slot_b.tiet, slot_a.tiet
    
    db.commit()
    db.refresh(slot_a)
    db.refresh(slot_b)
    
    return {"slot_a": slot_a, "slot_b": slot_b, "canh_bao": []}
