import pandas as pd
import random
import logging
import time
from sqlalchemy.orm import Session
from models.models import Nilai, Matakuliah


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def generate_nilai(db: Session, num_mahasiswa: int = 1000000):  
  
    try:
        mahasiswa_df = pd.read_excel('excel/mahasiswa.xlsx')
    except FileNotFoundError:
        logging.error("File mahasiswa.xlsx tidak ditemukan. Pastikan file ada di folder 'excel'.")
        return
    except Exception as e:
        logging.error(f"Terjadi kesalahan saat membaca file Excel: {e}")
        return

  
    if mahasiswa_df.empty:
        logging.error("Data mahasiswa kosong. Pastikan file Excel memiliki data.")
        return

    
    mata_kuliah_list = db.query(Matakuliah).all()

    
    if len(mata_kuliah_list) < 10:
        logging.error("Jumlah mata kuliah tidak cukup. Pastikan ada setidaknya 10 mata kuliah di database.")
        return

    
    num_mahasiswa = min(num_mahasiswa, len(mahasiswa_df))

    
    nilai_objects = []
    batch_size = 200000  

    
    start_time = time.time()

    for i in range(num_mahasiswa):
        mahasiswa = mahasiswa_df.iloc[i]
        
       
        selected_matakuliah = mata_kuliah_list[:10]  

        
        for matakuliah in selected_matakuliah:
            nilai = random.randint(40, 100)  

            
            nilai_obj = Nilai(
                nim=str(int(mahasiswa['nim'])),  
                nama_mahasiswa=mahasiswa['nama'],
                id_mk=int(matakuliah.id_mk),  
                nilai=nilai,
                kelas=mahasiswa['kelas']
            )

            nilai_objects.append(nilai_obj)

            
            if len(nilai_objects) >= batch_size:
                logging.info(f"Menambahkan {len(nilai_objects)} nilai ke database...")
                try:
                    db.bulk_save_objects(nilai_objects)
                    db.commit()  
                    logging.info("Batch berhasil disimpan.")
                except Exception as e:
                    db.rollback()  
                    logging.error(f"Gagal menambahkan nilai: {e}")
                finally:
                    nilai_objects.clear() 

    
    if nilai_objects:
        logging.info(f"Menambahkan sisa {len(nilai_objects)} nilai ke database...")
        try:
            db.bulk_save_objects(nilai_objects)
            db.commit()
            logging.info("Batch terakhir berhasil disimpan.")
        except Exception as e:
            db.rollback()  
            logging.error(f"Gagal menambahkan nilai: {e}")

    
    end_time = time.time()
    elapsed_time = end_time - start_time
    logging.info(f"Berhasil menambahkan {num_mahasiswa * 10} nilai ke database.")  
    logging.info(f"Waktu yang diperlukan: {elapsed_time:.2f} detik.")
