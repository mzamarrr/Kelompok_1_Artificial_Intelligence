from sqlalchemy.orm import Session
import app.models as models
import app.schemas as schemas

def get_obat(db: Session, obat_id: int):
    return db.query(models.Obat).filter(models.Obat.id == obat_id).first()

def get_obats(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Obat).offset(skip).limit(limit).all()

def create_obat(db: Session, obat: schemas.ObatCreate):
    db_obat = models.Obat(**obat.model_dump())
    db.add(db_obat)
    db.commit()
    db.refresh(db_obat)
    return db_obat

def update_obat(db: Session, obat_id: int, obat: schemas.ObatUpdate):
    db_obat = get_obat(db, obat_id)
    if db_obat:
        update_data = obat.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_obat, key, value)
        db.commit()
        db.refresh(db_obat)
    return db_obat

def delete_obat(db: Session, obat_id: int):
    db_obat = get_obat(db, obat_id)
    if db_obat:
        db.delete(db_obat)
        db.commit()
    return db_obat
