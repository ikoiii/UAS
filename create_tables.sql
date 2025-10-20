USE UAS;

CREATE TABLE matakuliah (
    id_mk INT PRIMARY KEY IDENTITY(1,1),
    nama_mk VARCHAR(255) NOT NULL,
    sks INT
);


CREATE TABLE nilai (
    id_nilai INT PRIMARY KEY IDENTITY(1,1),
    nim VARCHAR(255),
    nama_mahasiswa VARCHAR(255),  
    id_mk INT,
    nilai FLOAT,
    kelas VARCHAR(255),
    FOREIGN KEY (id_mk) REFERENCES matakuliah(id_mk) ON DELETE CASCADE
);