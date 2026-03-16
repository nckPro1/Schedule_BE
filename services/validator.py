from database.models import GiaoVien, PhanCong, TKBSlot
from schemas.schemas import CanhBao


def validate_before_solve(db) -> list[str]:
    """
    Kiểm tra tính hợp lệ trước khi chạy solver.
    Trả về list errors. Nếu rỗng → OK cho chạy.
    """
    errors = []
    gvs = db.query(GiaoVien).filter_by(active=True).all()
    pcs = db.query(PhanCong).all()
    pc_by_gv = {}
    for pc in pcs:
        pc_by_gv.setdefault(pc.ma_gv, []).append(pc)

    # 1. GV active không có phân công nào
    for gv in gvs:
        if gv.ma_gv not in pc_by_gv:
            errors.append(f"GV {gv.ho_ten} ({gv.ma_gv}): không có phân công chuyên môn")

    # 2. Tổng tiết GV quá thấp hoặc quá cao
    for gv in gvs:
        tong = sum(pc.so_tiet_tuan for pc in pc_by_gv.get(gv.ma_gv, []))
        if tong < 10 or tong > 25:
            errors.append(
                f"GV {gv.ho_ten} ({gv.ma_gv}): tổng tiết {tong} ngoài khoảng hợp lệ (10–25)"
            )

    # 3. Trùng lớp-môn (2 GV dạy cùng lớp cùng môn)
    seen = {}
    for pc in pcs:
        key = (pc.lop, pc.mon)
        if key in seen:
            errors.append(
                f"Trùng phân công: lớp {pc.lop} môn {pc.mon} "
                f"có 2 GV ({seen[key]} và {pc.ma_gv})"
            )
        seen[key] = pc.ma_gv

    # 4. GV inactive vẫn còn phân công
    active_codes = {gv.ma_gv for gv in gvs}
    for pc in pcs:
        if pc.ma_gv not in active_codes:
            errors.append(
                f"Phân công cho GV không còn dạy: {pc.ma_gv} "
                f"(lớp {pc.lop}, môn {pc.mon})"
            )

    return errors


def check_slot_change(
    new_thu: int, new_buoi: str, new_tiet: int,
    ma_gv: str, lop: str, mon: str,
    all_slots: list[TKBSlot],
    exclude_slot_id: int | None = None
) -> list[CanhBao]:
    """
    Kiểm tra khi thêm/sửa 1 slot. Trả về list cảnh báo.
    Nếu có cảnh báo loại 'hard' → client không được lưu (422).
    """
    canh_bao = []
    check_slots = [s for s in all_slots if s.id != exclude_slot_id]

    # HARD: GV trùng lịch ở slot mới
    gv_conflict = [
        s for s in check_slots
        if s.ma_gv == ma_gv
        and s.thu == new_thu
        and s.buoi == new_buoi
        and s.tiet == new_tiet
    ]
    if gv_conflict:
        canh_bao.append(CanhBao(
            loai="hard",
            ma_gv=ma_gv,
            mo_ta=f"GV đã có tiết ở Thứ {new_thu} buổi {new_buoi} tiết {new_tiet}",
            slot_ids=[s.id for s in gv_conflict]
        ))

    # HARD: Lớp trùng lịch ở slot mới
    lop_conflict = [
        s for s in check_slots
        if s.lop == lop
        and s.thu == new_thu
        and s.buoi == new_buoi
        and s.tiet == new_tiet
    ]
    if lop_conflict:
        canh_bao.append(CanhBao(
            loai="hard",
            ma_gv=ma_gv,
            mo_ta=f"Lớp {lop} đã có tiết ở Thứ {new_thu} buổi {new_buoi} tiết {new_tiet}",
            slot_ids=[s.id for s in lop_conflict]
        ))

    # HARD: Có tiết 5 sáng thì không được tiết 1 chiều cùng ngày
    gv_slots_day = [
        s for s in check_slots
        if s.ma_gv == ma_gv and s.thu == new_thu
    ]
    has_tiet5_sang = any(s.buoi == 'sang' and s.tiet == 5 for s in gv_slots_day)
    has_tiet1_chieu = any(s.buoi == 'chieu' and s.tiet == 1 for s in gv_slots_day)
    if (new_buoi == 'chieu' and new_tiet == 1 and has_tiet5_sang) or \
       (new_buoi == 'sang' and new_tiet == 5 and has_tiet1_chieu):
        canh_bao.append(CanhBao(
            loai="hard",
            ma_gv=ma_gv,
            mo_ta="GV có tiết 5 sáng không được xếp tiết 1 chiều cùng ngày",
            slot_ids=[]
        ))

    # SOFT: 3 tiết liên tục sau khi thêm slot này
    gv_slots_session = [
        s.tiet for s in check_slots
        if s.ma_gv == ma_gv and s.thu == new_thu and s.buoi == new_buoi
    ] + [new_tiet]
    gv_slots_session.sort()
    for i in range(len(gv_slots_session) - 2):
        if gv_slots_session[i+2] - gv_slots_session[i] == 2:
            canh_bao.append(CanhBao(
                loai="soft",
                ma_gv=ma_gv,
                mo_ta=f"GV có 3 tiết liên tiếp vào Thứ {new_thu} buổi {new_buoi}",
                slot_ids=[]
            ))
            break

    # SOFT: 1 tiết đơn lẻ trong buổi
    total_in_session = len(gv_slots_session)
    if total_in_session == 1:
        canh_bao.append(CanhBao(
            loai="soft",
            ma_gv=ma_gv,
            mo_ta=f"GV chỉ có 1 tiết đơn lẻ vào Thứ {new_thu} buổi {new_buoi}",
            slot_ids=[]
        ))

    return canh_bao
