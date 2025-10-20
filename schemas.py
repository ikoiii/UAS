from pydantic import BaseModel
from typing import Any, List, Optional


class MahasiswaBase(BaseModel):
    nim: str
    nama: str
    kelas: str
    jenis_kelamin: str

class MahasiswaCreate(MahasiswaBase):
    pass

class MahasiswaUpdate(MahasiswaBase):
    pass

class Mahasiswa(MahasiswaBase):
    class Config:
        from_attributes = True


class MatakuliahBase(BaseModel):
    nama_mk: str
    sks: int

class MatakuliahCreate(MatakuliahBase):
    pass  

class MatakuliahUpdate(MatakuliahBase):
    pass  

class Matakuliah(MatakuliahBase):
    id_mk: int  
    class Config:
        from_attributes = True


class NilaiBase(BaseModel):
    nim: str
    id_mk: int
    nilai: float

class NilaiCreate(NilaiBase):
    pass

class NilaiUpdate(NilaiBase):
    pass  

class Nilai(NilaiBase):
    id_nilai: int  
    class Config:
        from_attributes = True
        
class NilaiResponse(BaseModel):
    nim: str
    nama_mahasiswa: str
    id_mk: int
    nama_matakuliah: str
    nilai: float

class NilaiMatakuliah(BaseModel):
    id_mk: int
    nama_matakuliah: str
    nilai: float

class ResponseData(BaseModel):
    nim: str
    nama: str
    kelas: str
    jenis_kelamin: str
    data: List[NilaiMatakuliah]
    class Config:
        from_attributes = True

class StatistikResponse(BaseModel):
    total_mahasiswa: int
    rata_rata_nilai: float
    distribusi_nilai: dict

class ResponseModel(BaseModel):
    status: str
    code: int
    data: Optional[List[Any]]