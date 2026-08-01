from pydantic import BaseModel
from typing import Optional

class ObatBase(BaseModel):
    nama: str
    kategori: str
    harga: float
    stok: int
    deskripsi: Optional[str] = None

class ObatCreate(ObatBase):
    pass

class ObatUpdate(BaseModel):
    nama: Optional[str] = None
    kategori: Optional[str] = None
    harga: Optional[float] = None
    stok: Optional[int] = None
    deskripsi: Optional[str] = None

class Obat(ObatBase):
    id: int

    class Config:
        from_attributes = True # Menggantikan orm_mode pada Pydantic v2
