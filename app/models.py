from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Obat(Base):
    __tablename__ = "obat"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String, index=True)
    kategori = Column(String, index=True)
    harga = Column(Float)
    stok = Column(Integer)
    deskripsi = Column(String)
