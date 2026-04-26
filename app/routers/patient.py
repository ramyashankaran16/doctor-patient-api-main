# patient

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.DATABASE import get_db
from app.models import Patient
from app.schemas import PatientCreate

router = APIRouter()

@router.post("/")
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    new_patient = Patient(**patient.dict())
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient

@router.get("/")
def get_patients(db: Session = Depends(get_db)):
    return db.query(Patient).all()