from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.connection import engine
from database import models
from routers import giao_vien, phan_cong, dinh_muc, rang_buoc, import_excel, tkb, export, chat

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TKB AI Backend",
    description="Hệ thống quản lý thời khoá biểu trường THCS",
    version="2.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(giao_vien.router, prefix="/api/giao-vien", tags=["Giáo viên"])
app.include_router(phan_cong.router, prefix="/api/phan-cong", tags=["Phân công"])
app.include_router(dinh_muc.router, prefix="/api/dinh-muc", tags=["Định mức"])
app.include_router(rang_buoc.router, prefix="/api/rang-buoc", tags=["Ràng buộc"])
app.include_router(import_excel.router, prefix="/api/import", tags=["Import"])
app.include_router(tkb.router, prefix="/api/tkb", tags=["TKB"])
app.include_router(export.router, prefix="/api/export", tags=["Export"])
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])

@app.get("/")
def root():
    return {"message": "TKB AI Backend v2.0"}
