# doctor

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas import DoctorCreate
from app.crud import doctor as doctor_crud
from app.db.DATABASE import get_db


router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    return doctor_crud.create(db, doctor)


@router.get("/")
def get_doctors(db: Session = Depends(get_db)):
    return doctor_crud.get_all(db)


@router.get("/{doctor_id}")
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doc = doctor_crud.get_by_id(db, doctor_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doc


# Update Doctor
@router.put("/{doctor_id}")
def update_doctor(doctor_id: int, doctor: DoctorCreate, db: Session = Depends(get_db)):
    updated = doctor_crud.update(db, doctor_id, doctor)
    if not updated:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return updated


# Delete Doctor
@router.delete("/{doctor_id}")
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    deleted = doctor_crud.delete(db, doctor_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return {"message": "Doctor deleted successfully"}


# Filter by specialization
@router.get("/filter/")
def filter_doctors(specialization: str, db: Session = Depends(get_db)):
    return doctor_crud.get_by_specialization(db, specialization)


# Toggle active
@router.patch("/{doctor_id}/toggle")
def toggle_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doc = doctor_crud.toggle_active(db, doctor_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doc

@router.get("/")
def get_doctors(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    
):
    doctors = doctor_crud.get_all(db)
    return doctors[skip: skip + limit]