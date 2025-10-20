from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from models.models import Matakuliah
from models.models import Matakuliah as MatakuliahModel
from schemas import MatakuliahCreate, MatakuliahUpdate
from fastapi import HTTPException

class MatakuliahRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, matakuliah: MatakuliahCreate):
        
        max_id = self.db.query(Matakuliah).order_by(Matakuliah.id_mk.desc()).first()
        new_id = (max_id.id_mk + 1) if max_id else 1  

        new_matakuliah = Matakuliah(
            id_mk=new_id,  
            nama_mk=matakuliah.nama_mk,
            sks=matakuliah.sks
        )
        try:
            self.db.add(new_matakuliah)
            self.db.commit()
            self.db.refresh(new_matakuliah)
            return new_matakuliah
        except IntegrityError:
            self.db.rollback()  
            raise HTTPException(status_code=400, detail="Matakuliah with this ID already exists")
        
    def get_matakuliah_by_id(self, id_mk: int):
        return self.db.query(MatakuliahModel).filter(MatakuliahModel.id_mk == id_mk).first()

    def read(self, id_mk: int):
        return self.db.query(Matakuliah).filter(Matakuliah.id_mk == id_mk).first()

    def read_all(self):
        return self.db.query(Matakuliah).all()

    def update(self, id_mk: int, matakuliah: MatakuliahUpdate):
        db_matakuliah = self.read(id_mk)
        if db_matakuliah:
            for key, value in matakuliah.dict().items():
                setattr(db_matakuliah, key, value)
            self.db.commit()
            return db_matakuliah
        raise HTTPException(status_code=404, detail="Matakuliah not found")

    def delete(self, id_mk: int):
        db_matakuliah = self.read(id_mk)
        if db_matakuliah:
            self.db.delete(db_matakuliah)
            self.db.commit()
            return True
        raise HTTPException(status_code=404, detail="Matakuliah not found")
    
