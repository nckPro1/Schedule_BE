from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class GiaoVien(Base):
    __tablename__ = "giao_vien"

    id                   = Column(Integer, primary_key=True)
    ma_gv                = Column(String, unique=True, nullable=False)
    ho_ten               = Column(String, nullable=False)
    to_chuyen_mon        = Column(String)
    chuc_vu              = Column(String, nullable=True)
    so_tiet_kiem_nhiem   = Column(Integer, default=0)
    so_tiet_chuyen_mon   = Column(Integer, default=0)
    tong_tiet            = Column(Integer, default=0)
    lop_chu_nhiem        = Column(String, nullable=True)
    so_tiet_chu_nhiem    = Column(Integer, default=0)
    cong_tac_kiem_nhiem  = Column(String, nullable=True)
    so_tiet_cong_tac     = Column(Integer, default=0)
    active               = Column(Boolean, default=True)


class PhanCong(Base):
    __tablename__ = "phan_cong"

    id             = Column(Integer, primary_key=True)
    ma_gv          = Column(String, ForeignKey("giao_vien.ma_gv"), nullable=False)
    lop            = Column(String, nullable=False)
    mon            = Column(String, nullable=False)
    so_tiet_tuan   = Column(Integer, nullable=False)


class DinhMuc(Base):
    __tablename__ = "dinh_muc"

    id             = Column(Integer, primary_key=True)
    khoi           = Column(String, nullable=False)
    mon            = Column(String, nullable=False)
    so_tiet_tuan   = Column(Integer, nullable=True)
    gioi_han_buoi  = Column(Integer, nullable=True)


class RangBuoc(Base):
    __tablename__ = "rang_buoc"

    id              = Column(Integer, primary_key=True)
    mo_ta           = Column(String, nullable=False)
    loai            = Column(String, nullable=False)
    rule_ky_thuat   = Column(JSON, nullable=True)
    active          = Column(Boolean, default=True)


class TKBSlot(Base):
    __tablename__ = "tkb_slot"

    id        = Column(Integer, primary_key=True)
    ma_gv     = Column(String, ForeignKey("giao_vien.ma_gv"), nullable=False)
    lop       = Column(String, nullable=False)
    mon       = Column(String, nullable=False)
    thu       = Column(Integer, nullable=False)
    buoi      = Column(String, nullable=False)
    tiet      = Column(Integer, nullable=False)
    nam_hoc   = Column(String, default="2025-2026")
    hoc_ky    = Column(Integer, default=2)


class SolverJob(Base):
    __tablename__ = "solver_job"

    id        = Column(String, primary_key=True)
    status    = Column(String, default="running")
    progress  = Column(Integer, default=0)
    log       = Column(JSON, default=[])
    error     = Column(String, nullable=True)
