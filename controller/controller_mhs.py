from fastapi import APIRouter, Depends
import pandas as pd
import time
from sqlalchemy.orm import Session
from database.database import get_db
from schemas import ResponseModel
from schemas import MahasiswaCreate, MahasiswaUpdate
from repository.repo_nilai import NilaiRepository
from repository.repos_matakuliah import MatakuliahRepository

router = APIRouter()

EXCEL_FILE_PATH = 'excel/mahasiswa.xlsx'
mahasiswa_cache = None

def load_mahasiswa_data():
    global mahasiswa_cache
    if mahasiswa_cache is None:
        mahasiswa_cache = pd.read_excel(EXCEL_FILE_PATH)
        mahasiswa_cache['nim'] = mahasiswa_cache['nim'].astype(str)

@router.post("/mahasiswa/", response_model=ResponseModel)
def create_mahasiswa(mahasiswa: MahasiswaCreate):
    load_mahasiswa_data()  

    if mahasiswa.nim in mahasiswa_cache['nim'].values:
        return ResponseModel(
            status="Gagal",
            code=400,
            data=[{"detail": "NIM already exists"}]
        )

    new_mahasiswa = pd.DataFrame({
        'nim': [mahasiswa.nim],
        'nama': [mahasiswa.nama],
        'kelas': [mahasiswa.kelas],
        'jenis_kelamin': [mahasiswa.jenis_kelamin]
    })

    mahasiswa_cache = pd.concat([mahasiswa_cache, new_mahasiswa], ignore_index=True)
    mahasiswa_cache.to_excel(EXCEL_FILE_PATH, index=False)

    return ResponseModel(
        status="Berhasil",
        code=200,
        data=[mahasiswa.dict()]  # Mengembalikan data mahasiswa yang baru ditambahkan
    )

@router.get("/mahasiswa/{nim}", response_model=ResponseModel)
def read_mahasiswa(nim: str, db: Session = Depends(get_db)):
    start_time = time.time() 
    load_mahasiswa_data()  # Load data if not already loaded

    db_mahasiswa = mahasiswa_cache[mahasiswa_cache['nim'] == nim]

    if db_mahasiswa.empty:
        return ResponseModel(
            status="Gagal",
            code=404,
            data=[{"detail": "Mahasiswa not found"}]
        )

    nilai_repo = NilaiRepository(db)
    nilai_list = nilai_repo.get_nilai_by_mahasiswa(nim)

    matakuliah_repo = MatakuliahRepository(db)

    response_data = {
        "nim": str(db_mahasiswa.iloc[0]['nim']),
        "nama": db_mahasiswa.iloc[0]['nama'],
        "data": []
    }

    for nilai in nilai_list:
        matakuliah = matakuliah_repo.get_matakuliah_by_id(nilai.id_mk)
        if matakuliah:
            response_data["data"].append({
                "id_mk": matakuliah.id_mk,
                "nama_matakuliah": matakuliah.nama_mk,
                "nilai": nilai.nilai
            })

    end_time = time.time() 
    elapsed_time = end_time - start_time  
    print(f"Waktu yang diperlukan untuk mencari NIM {nim}: {elapsed_time:.2f} detik") 

    return ResponseModel(
        status="Berhasil",
        code=200,
        data=[response_data]
    )

@router.get("/mahasiswa/", response_model=ResponseModel)
def read_all_mahasiswa():
    load_mahasiswa_data()  # Load data if not already loaded
    return ResponseModel(
        status="Berhasil",
        code=200,
        data=mahasiswa_cache.to_dict(orient='records')
    )

@router.put("/mahasiswa/{nim}", response_model=ResponseModel)
def update_mahasiswa(nim: str, mahasiswa: MahasiswaUpdate):
    load_mahasiswa_data()  # Load data if not already loaded

    index = mahasiswa_cache[mahasiswa_cache['nim'] == nim].index

    if index.empty:
        return ResponseModel(
            status="Gagal",
            code=404,
            data=[{"detail": "Mahasiswa not found"}]
        )

    mahasiswa_cache.loc[index, 'nama'] = mahasiswa.nama
    mahasiswa_cache.loc[index, 'kelas'] = mahasiswa.kelas
    mahasiswa_cache.loc[index, 'jenis_kelamin'] = mahasiswa.jenis_kelamin
    mahasiswa_cache.to_excel(EXCEL_FILE_PATH, index=False)

    return ResponseModel(
        status="Berhasil",
        code=200,
        data=[mahasiswa.dict()]  # Mengembalikan data mahasiswa yang diperbarui
    )

@router.delete("/mahasiswa/{nim}", response_model=ResponseModel)
def delete_mahasiswa(nim: str):
    load_mahasiswa_data()  # Load data if not already loaded

    if nim not in mahasiswa_cache['nim'].values:
        return ResponseModel(
            status="Gagal",
            code=404,
            data=[{"detail": "Mahasiswa not found"}]
        )

    mahasiswa_cache = mahasiswa_cache[mahasiswa_cache['nim'] != nim]
    mahasiswa_cache.to_excel(EXCEL_FILE_PATH, index=False)  

    return ResponseModel(
        status="Berhasil",
        code=200,
        data=[{"detail": "Mahasiswa deleted successfully"}]
    )
