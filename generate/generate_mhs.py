import pandas as pd
import random
from faker import Faker

fake = Faker('id_ID') 

def generate_mahasiswa(total_mahasiswa: int, output_file: str):
    mahasiswa_data = []
    kelas_count = 1
    anggota_per_kelas = 32

    for i in range(total_mahasiswa):
        if i % anggota_per_kelas == 0 and i > 0:
            kelas_count += 1 

        mahasiswa = {
            "nim": f"2310{i + 1:06d}",
            "nama": fake.name(),
            "kelas": f"03TPLM{kelas_count:03d}",  
            "jenis_kelamin": random.choice(['Laki-laki', 'Perempuan']),
        }
        mahasiswa_data.append(mahasiswa)

    df = pd.DataFrame(mahasiswa_data)
    df.to_excel(output_file, index=False)
    print(f"Berhasil menyimpan {total_mahasiswa} mahasiswa ke {output_file}.")

