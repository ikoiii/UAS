import logging
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


DATABASE_URL = (
    "mssql+pyodbc://LAPTOP-8MMRH3O6/UAS?"
    "driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes&timeout=60"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

try:
    with engine.connect() as connection:
        logger.info("Terhubung ke database berhasil.")
except Exception as e:
    logger.error(f"Koneksi ke database gagal: {e}")
    raise
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
