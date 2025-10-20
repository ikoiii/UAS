from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class Mahasiswa(Base):
    __tablename__ = 'mahasiswa'

    nim = Column(String(255), primary_key=True)
    nama = Column(String(255), nullable=True)
    kelas = Column(String(255), nullable=True)
    jenis_kelamin = Column(String(255), nullable=True)

   
    nilai = relationship("Nilai", back_populates="mahasiswa")
    
   
   
class Matakuliah(Base):
    __tablename__ = 'matakuliah'
    
    id_mk = Column(Integer, primary_key=True, index=True)
    nama_mk = Column(String)
    sks = Column(Integer) 
    
    
    nilai = relationship("Nilai", back_populates="matakuliah")

class Nilai(Base):
    __tablename__ = 'nilai'
    
    id_nilai = Column(Integer, primary_key=True, index=True)
    nim = Column(String, ForeignKey('mahasiswa.nim'))
    id_mk = Column(Integer, ForeignKey('matakuliah.id_mk'))
    nilai = Column(Integer)
    nama_mahasiswa = Column(String)  
    kelas = Column(String)  
    
    mahasiswa = relationship("Mahasiswa", back_populates="nilai")
    matakuliah = relationship("Matakuliah", back_populates="nilai")
