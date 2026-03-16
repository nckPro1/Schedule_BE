# TODO: Implement Excel parser
# This service will parse uploaded Excel files containing teacher assignments

import pandas as pd
from datetime import datetime


def parse_excel(file_bytes: bytes) -> dict:
    """
    Đọc tất cả sheets, nhận diện và parse từng sheet.
    Trả về dict chứa data đã parse + danh sách lỗi.
    """
    result = {
        "giao_vien": [],
        "phan_cong": [],
        "dinh_muc": [],
        "rang_buoc": [],
        "errors": []
    }
    
    # TODO: Implement parsing logic
    result["errors"].append("Chức năng đang phát triển")
    
    return result
