# TKB AI Backend

Hệ thống quản lý thời khoá biểu trường THCS với FastAPI và OR-Tools.

## Cài đặt

```bash
# Tạo virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# hoặc
venv\Scripts\activate  # Windows

# Cài đặt dependencies
pip install -r requirements.txt

# Tạo file .env
cp .env.example .env
# Chỉnh sửa DATABASE_URL và GEMINI_API_KEY trong .env
```

## Chạy server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API docs: http://localhost:8000/docs

## Cấu trúc

- `database/` - Models và connection
- `routers/` - API endpoints
- `services/` - Business logic
- `schemas/` - Pydantic schemas
