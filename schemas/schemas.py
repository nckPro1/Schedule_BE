from pydantic import BaseModel
from typing import Optional


# GiaoVien schemas
class GiaoVienCreate(BaseModel):
    ho_ten: str
    to_chuyen_mon: Optional[str] = None
    chuc_vu: Optional[str] = None
    so_tiet_kiem_nhiem: int = 0
    so_tiet_chuyen_mon: int = 0
    tong_tiet: int = 0
    lop_chu_nhiem: Optional[str] = None
    so_tiet_chu_nhiem: int = 0
    cong_tac_kiem_nhiem: Optional[str] = None
    so_tiet_cong_tac: int = 0
    active: bool = True


class GiaoVienUpdate(BaseModel):
    ho_ten: Optional[str] = None
    to_chuyen_mon: Optional[str] = None
    chuc_vu: Optional[str] = None
    so_tiet_kiem_nhiem: Optional[int] = None
    so_tiet_chuyen_mon: Optional[int] = None
    tong_tiet: Optional[int] = None
    lop_chu_nhiem: Optional[str] = None
    so_tiet_chu_nhiem: Optional[int] = None
    cong_tac_kiem_nhiem: Optional[str] = None
    so_tiet_cong_tac: Optional[int] = None
    active: Optional[bool] = None


class GiaoVienResponse(BaseModel):
    id: int
    ma_gv: str
    ho_ten: str
    to_chuyen_mon: Optional[str]
    chuc_vu: Optional[str]
    so_tiet_kiem_nhiem: int
    so_tiet_chuyen_mon: int
    tong_tiet: int
    lop_chu_nhiem: Optional[str]
    so_tiet_chu_nhiem: int
    cong_tac_kiem_nhiem: Optional[str]
    so_tiet_cong_tac: int
    active: bool

    class Config:
        from_attributes = True


# PhanCong schemas
class PhanCongCreate(BaseModel):
    ma_gv: str
    lop: str
    mon: str
    so_tiet_tuan: int


class PhanCongUpdate(BaseModel):
    ma_gv: Optional[str] = None
    lop: Optional[str] = None
    mon: Optional[str] = None
    so_tiet_tuan: Optional[int] = None


class PhanCongResponse(BaseModel):
    id: int
    ma_gv: str
    lop: str
    mon: str
    so_tiet_tuan: int

    class Config:
        from_attributes = True


# DinhMuc schemas
class DinhMucUpdate(BaseModel):
    id: Optional[int] = None
    khoi: str
    mon: str
    so_tiet_tuan: Optional[int] = None
    gioi_han_buoi: Optional[int] = None


class DinhMucResponse(BaseModel):
    id: int
    khoi: str
    mon: str
    so_tiet_tuan: Optional[int]
    gioi_han_buoi: Optional[int]

    class Config:
        from_attributes = True


# RangBuoc schemas
class RangBuocCreate(BaseModel):
    mo_ta: str
    loai: str


class RangBuocUpdate(BaseModel):
    mo_ta: Optional[str] = None
    loai: Optional[str] = None
    rule_ky_thuat: Optional[dict] = None
    active: Optional[bool] = None


class RangBuocResponse(BaseModel):
    id: int
    mo_ta: str
    loai: str
    rule_ky_thuat: Optional[dict]
    active: bool

    class Config:
        from_attributes = True


# TKBSlot schemas
class TKBSlotCreate(BaseModel):
    ma_gv: str
    lop: str
    mon: str
    thu: int
    buoi: str
    tiet: int


class TKBSlotUpdate(BaseModel):
    lop: Optional[str] = None
    mon: Optional[str] = None
    thu: Optional[int] = None
    buoi: Optional[str] = None
    tiet: Optional[int] = None


class TKBSlotResponse(BaseModel):
    id: int
    ma_gv: str
    lop: str
    mon: str
    thu: int
    buoi: str
    tiet: int
    nam_hoc: str
    hoc_ky: int

    class Config:
        from_attributes = True


# Special schemas
class SlotSwapRequest(BaseModel):
    slot_a_id: int
    slot_b_id: int


class SlotMoveRequest(BaseModel):
    slot_id: int
    thu: int
    buoi: str
    tiet: int


class CanhBao(BaseModel):
    loai: str
    ma_gv: str
    mo_ta: str
    slot_ids: list[int]


class TKBSummary(BaseModel):
    so_gv: int
    so_lop: int
    so_rang_buoc_hard: int
    so_rang_buoc_soft: int
    so_phan_cong: int


class ImportPreviewResponse(BaseModel):
    giao_vien: list[dict]
    phan_cong: list[dict]
    dinh_muc: list[dict]
    rang_buoc: list[dict]
    errors: list[str]


class ChatRequest(BaseModel):
    message: str
    context: dict


class ChatResponse(BaseModel):
    reply: str
    action: Optional[str] = None
    action_data: Optional[dict] = None
