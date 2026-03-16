import google.generativeai as genai
import os
import json
import time
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.environ.get("GEMINI_API_KEY", ""))
model = genai.GenerativeModel("gemini-2.0-flash-exp")


def call_gemini(prompt: str) -> str:
    time.sleep(0.5)  # tránh rate limit free tier
    response = model.generate_content(prompt)
    return response.text


PARSE_CONSTRAINT_PROMPT = """
Bạn là hệ thống phân tích ràng buộc thời khoá biểu trường THCS Việt Nam.
Hãy chuyển ràng buộc tiếng Việt thành JSON kỹ thuật.

Ràng buộc: {mo_ta}

Trả về JSON (không giải thích, không markdown):
{{
  "type": "no_consecutive" | "max_per_session" | "max_sessions_per_week"
        | "no_single_period" | "session_gap" | "no_double_session"
        | "teacher_condition" | "custom",
  "target": "all" | "subject:[Toán,Văn]" | "grade:[6,7]"
           | "teacher_condition:[co_con_nho]" | "teacher:[ma_gv]",
  "params": {{
    "max": 2,
    "consecutive": 3
  }}
}}
"""

PARSE_EXCEL_PROMPT = """
Bạn nhận được dữ liệu thô từ sheet Excel bảng phân công chuyên môn giáo viên THCS.
Dữ liệu raw (JSON từ pandas, có thể lộn xộn):
{raw_data}

Trích xuất và trả về JSON (không giải thích, không markdown):
{{
  "giao_vien": [
    {{
      "ho_ten": "Nguyễn Công Kiên",
      "to_chuyen_mon": "TOÁN-TIN",
      "chuc_vu": "TTCM",
      "so_tiet_kiem_nhiem": 3,
      "phan_cong": [
        {{"lop": "9/3", "mon": "Toán", "so_tiet_tuan": 2}},
        {{"lop": "9/9", "mon": "Toán", "so_tiet_tuan": 2}}
      ],
      "lop_chu_nhiem": "9/3",
      "so_tiet_chu_nhiem": 5,
      "cong_tac_kiem_nhiem": "BD 9",
      "so_tiet_cong_tac": 3,
      "active": true
    }}
  ],
  "errors": ["dòng X không parse được vì ..."]
}}

Quy tắc quan trọng:
- active = false nếu ghi chú: 'Hết hợp đồng', 'Hộ sản', 'Không còn dạy'
- Cột lớp CN có thể bị Excel convert thành ngày (2026-06-20) → đọc thành 6/20
- Phân công dạng 'Toán 9/3,9; HĐTN(CĐ) 9/3,9' → tách ra từng dòng
- Phân công có số tiết ghi kèm vd '(4 tiết)' → dùng số đó làm so_tiet_tuan
- Chỉ trả về JSON thuần, không có ```json hay giải thích
"""

CHAT_SYSTEM_PROMPT = """
Bạn là trợ lý AI của hệ thống quản lý thời khoá biểu trường THCS.

Context hiện tại:
- Tóm tắt: {tkb_summary}
- Cảnh báo đang có: {canh_bao}
- Ràng buộc đang áp dụng: {rang_buoc}

Khả năng của bạn:
1. Trả lời câu hỏi về TKB dựa trên context
2. Phân tích và giải thích vấn đề trong TKB
3. Thêm ràng buộc khi được yêu cầu
4. Đề xuất tạo lại TKB khi cần

Khi thêm ràng buộc, trả về:
{{
  "reply": "...",
  "action": "add_constraint",
  "action_data": {{"mo_ta": "...", "loai": "hard|soft"}}
}}

Khi đề xuất tạo lại TKB:
{{
  "reply": "...",
  "action": "regenerate",
  "action_data": null
}}

Trường hợp thông thường:
{{
  "reply": "...",
  "action": null,
  "action_data": null
}}

Trả lời tiếng Việt, ngắn gọn, thực tế. Chỉ trả về JSON.
"""

EXPLAIN_FAIL_PROMPT = """
Solver OR-Tools CP-SAT không tìm được nghiệm cho bài toán xếp thời khoá biểu.

Thông tin:
- Số GV: {so_gv}
- Số lớp: {so_lop}
- Ràng buộc hard: {hard_constraints}
- Thông báo lỗi: {solver_error}

Giải thích nguyên nhân bằng tiếng Việt đơn giản (2–3 câu)
và đề xuất 2–3 hướng khắc phục cụ thể.
Không dùng thuật ngữ kỹ thuật.
"""
