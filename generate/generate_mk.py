from sqlalchemy.orm import Session
import random
from models.models import Matakuliah

def generate_mata_kuliah(db: Session, num: int = 10000000):
    matakuliah_data = [
        "Matematika", "Fisika", "Kimia", "Biologi", "Pemrograman", 
        "Jaringan Komputer", "Sistem Operasi", "Kecerdasan Buatan", 
        "Analisis Algoritma", "Pendidikan Kewarganegaraan"
    ]
    
    batch_size = 100000 
    matakuliah_list = []

    for i in range(len(matakuliah_data)):
        matakuliah = Matakuliah(
            id_mk=i + 1,  
            nama_mk=matakuliah_data[i],
            sks=random.choice([2, 3, 4]),
        )
        matakuliah_list.append(matakuliah)

       
        if len(matakuliah_list) >= batch_size:
            db.bulk_save_objects(matakuliah_list)
            db.commit() 
            matakuliah_list = []  

   
    if matakuliah_list:
        db.bulk_save_objects(matakuliah_list)
        db.commit() 

    print(f"Berhasil menambahkan {len(matakuliah_data)} mata kuliah ke database.")


