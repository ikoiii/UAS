from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models.models import Nilai as NilaiModel
from schemas import NilaiCreate, NilaiUpdate
from fastapi import HTTPException

class NilaiRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, nilai: NilaiCreate):
        db_nilai = NilaiModel(
            nim=nilai.nim,
            id_mk=nilai.id_mk,
            nilai=nilai.nilai
        )
        try:
            self.db.add(db_nilai)
            self.db.commit()
            self.db.refresh(db_nilai)
            return db_nilai
        except IntegrityError:
            self.db.rollback()  
            raise HTTPException(status_code=400, detail="Nilai with this ID already exists")

    def read(self, nim: int):
        db_nilai = self.db.query(NilaiModel).filter(NilaiModel.nim == nim).first()
        if db_nilai is None:
            raise HTTPException(status_code=404, detail="Nilai not found")
        return db_nilai

    def read_all(self):
        return self.db.query(NilaiModel).all()

    def update(self, id_nilai: int, nilai: NilaiUpdate):
        db_nilai = self.read(id_nilai)
        for key, value in nilai.dict().items():
            setattr(db_nilai, key, value)
        self.db.commit()
        return db_nilai

    def delete(self, id_nilai: int):
        db_nilai = self.read(id_nilai)
        self.db.delete(db_nilai)
        self.db.commit()
        return {"detail": "Nilai deleted successfully"}

    def get_nilai_by_mahasiswa(self, nim: str):
        return self.db.query(NilaiModel).filter(NilaiModel.nim == nim).all()
    
    def get_nilai_by_mahasiswa_and_id_mk(self, nim: str, id_mk: str):
            return self.db.query(NilaiModel).filter(NilaiModel.nim == nim, NilaiModel.id_mk == id_mk).first()
