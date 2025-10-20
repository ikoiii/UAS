from fastapi import APIRouter
from controller.controller_mhs import router as mahasiswa_router
from controller.dummy_data import router as generate_mahasiswa
router = APIRouter()

router.include_router(generate_mahasiswa, prefix="/generate", tags=["GENERATE"])
router.include_router(mahasiswa_router, prefix="/mahasiswa", tags=["MAHASISWA"])


