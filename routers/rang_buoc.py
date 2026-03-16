from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from database.models import RangBuoc
from schemas.schemas import RangBuocCreate, RangBuocUpdate, RangBuocResponse
from services.gemini import call_gemini, PARSE_CONSTRAINT_PROMPT
import json

router = APIRouter()


@router.get("", response_model=list[RangBuocResponse])
def get_rang_buoc(db: Session = Depends(get_db)):
    return db.query(RangBuoc).all()


@router.post("", response_model=RangBuocResponse)
def create_rang_buoc(rb_data: RangBuocCreate, db: Session = Depends(get_db)):
    # Parse ràng buộc bằng Gemini
    prompt = PARSE_CONSTRAINT_PROMPT.format(mo_ta=rb_data.mo_ta)
    try:
        response = call_gemini(prompt)
        clean = response.strip().removeprefix("```json").removesuffix("```").strip()
        rule_ky_thuat = json.loads(clean)
    except Exception as e:
        rule_ky_thuat = {"error": str(e)}
    
    rb = RangBuoc(
        mo_ta=rb_data.mo_ta,
        loai=rb_data.loai,
        rule_ky_thuat=rule_ky_thuat
    )
    db.add(rb)
    db.commit()
    db.refresh(rb)
    return rb


@router.put("/{id}", response_model=RangBuocResponse)
def update_rang_buoc(id: int, rb_data: RangBuocUpdate, db: Session = Depends(get_db)):
    rb = db.query(RangBuoc).filter(RangBuoc.id == id).first()
    if not rb:
        raise HTTPException(status_code=404, detail="Không tìm thấy ràng buộc")
    
    for key, value in rb_data.model_dump(exclude_unset=True).items():
        setattr(rb, key, value)
    
    db.commit()
    db.refresh(rb)
    return rb


@router.delete("/{id}")
def delete_rang_buoc(id: int, db: Session = Depends(get_db)):
    rb = db.query(RangBuoc).filter(RangBuoc.id == id).first()
    if not rb:
        raise HTTPException(status_code=404, detail="Không tìm thấy ràng buộc")
    
    db.delete(rb)
    db.commit()
    return {"message": "Đã xóa ràng buộc"}


@router.patch("/{id}/toggle", response_model=RangBuocResponse)
def toggle_rang_buoc(id: int, db: Session = Depends(get_db)):
    rb = db.query(RangBuoc).filter(RangBuoc.id == id).first()
    if not rb:
        raise HTTPException(status_code=404, detail="Không tìm thấy ràng buộc")
    
    rb.active = not rb.active
    db.commit()
    db.refresh(rb)
    return rb
