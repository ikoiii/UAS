from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import ResponseModel
import time
from generate.generate_mhs import generate_mahasiswa  
from generate.generate_mk import generate_mata_kuliah  
from generate.generate_nilai import generate_nilai 
from database.database import get_db  

router = APIRouter()

@router.post("/generate-mahasiswa/", response_model=ResponseModel)
def create_mahasiswa(num: int, output_file: str = "mahasiswa.xlsx"):
    try:
        start_time = time.time() 
        mahasiswa_data = generate_mahasiswa(num, output_file) 
        end_time = time.time()  
        elapsed_time = end_time - start_time  

        return ResponseModel(
            status="Berhasil",
            code=200,
            data=[{
                "message": f"Berhasil menambahkan {num} mahasiswa ke {output_file}.",
                "waktu": elapsed_time
            }]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-mata-kuliah/", response_model=ResponseModel)
def create_mata_kuliah(num: int, db: Session = Depends(get_db)):
    start_time = time.time()  
    try:
        generate_mata_kuliah(db, num)  
        end_time = time.time()  
        elapsed_time = end_time - start_time  

        return ResponseModel(
            status="Berhasil",
            code=200,
            data=[{
                "message": f"Berhasil menambahkan {num} mata kuliah ke database.",
                "waktu": elapsed_time
            }]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-nilai/", response_model=ResponseModel)
def create_nilai(num: int, db: Session = Depends(get_db)):
    start_time = time.time()  
    try:
        generate_nilai(db, num)  
        end_time = time.time()  
        elapsed_time = end_time - start_time  

        return ResponseModel(
            status="Berhasil",
            code=200,
            data=[{
                "message": f"Berhasil menambahkan {num} nilai ke database.",
                "waktu": elapsed_time
            }]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
