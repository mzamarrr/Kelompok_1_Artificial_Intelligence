from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel

import app.models as models
import app.schemas as schemas
import app.crud as crud
import app.rag as rag
from app.database import engine, get_db

# Membuat seluruh tabel di SQLite berdasarkan models.py
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Aplikasi Apotek & Bot Ahli Gizi Anak (RAG)",
    description="Sistem Backend CRUD Obat dan Chatbot AI Retrieval-Augmented Generation (RAG) untuk Final Project UAS.",
    version="1.0.0"
)

# Konfigurasi agar FastAPI melayani file Frontend (HTML/CSS/JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", include_in_schema=False)
def read_root():
    return FileResponse("static/index.html")

# ==========================================
# ENDPOINT CRUD OBAT
# ==========================================

@app.post("/obat/", response_model=schemas.Obat, tags=["CRUD Obat"])
def create_obat(obat: schemas.ObatCreate, db: Session = Depends(get_db)):
    """Memasukkan data obat baru ke dalam database."""
    return crud.create_obat(db=db, obat=obat)

@app.get("/obat/", response_model=List[schemas.Obat], tags=["CRUD Obat"])
def read_obats(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Membaca daftar obat yang ada di database."""
    return crud.get_obats(db, skip=skip, limit=limit)

@app.get("/obat/{obat_id}", response_model=schemas.Obat, tags=["CRUD Obat"])
def read_obat(obat_id: int, db: Session = Depends(get_db)):
    """Mengambil detail satu obat berdasarkan ID."""
    db_obat = crud.get_obat(db, obat_id=obat_id)
    if db_obat is None:
        raise HTTPException(status_code=404, detail="Data Obat tidak ditemukan")
    return db_obat

@app.put("/obat/{obat_id}", response_model=schemas.Obat, tags=["CRUD Obat"])
def update_obat(obat_id: int, obat: schemas.ObatUpdate, db: Session = Depends(get_db)):
    """Memperbarui informasi obat yang ada."""
    db_obat = crud.update_obat(db, obat_id=obat_id, obat=obat)
    if db_obat is None:
        raise HTTPException(status_code=404, detail="Data Obat tidak ditemukan")
    return db_obat

@app.delete("/obat/{obat_id}", response_model=schemas.Obat, tags=["CRUD Obat"])
def delete_obat(obat_id: int, db: Session = Depends(get_db)):
    """Menghapus obat dari database."""
    db_obat = crud.delete_obat(db, obat_id=obat_id)
    if db_obat is None:
        raise HTTPException(status_code=404, detail="Data Obat tidak ditemukan")
    return db_obat


# ==========================================
# ENDPOINT AI RAG CHATBOT
# ==========================================

class ChatRequest(BaseModel):
    question: str

class ChatResponse(BaseModel):
    answer: str

@app.post("/chat", response_model=ChatResponse, tags=["Chatbot Asisten AI (RAG)"])
def chat_with_bot(request: ChatRequest):
    """
    Kirimkan pertanyaan seputar obat atau perhitungan gizi.
    Contoh: "Jika anak makan ayam 0.5 kg, berapa total kalori dan gizinya berdasarkan dokumen resmi?"
    """
    try:
        # Memuat chain RAG
        chain = rag.get_rag_chain()
        
        # Mengeksekusi chain dengan pertanyaan pengguna
        response = chain.invoke({"input": request.question})
        
        return ChatResponse(answer=response["answer"])
    
    except FileNotFoundError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Terjadi error pada proses AI: {str(e)}")
