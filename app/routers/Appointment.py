
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.DATABASE import get_db
from app.schemas import AppointmentCreate
from CRUD import Appointment as appointment_crud



router = APIRouter(prefix="/appointments", tags=["Appointments"])


# Create Appointment
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_appointment(data: AppointmentCreate, db: Session = Depends(get_db)):
    return appointment_crud.create(db, data)


# Get all appointments
@router.get("/")
def get_appointments(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),

):
    appointments = appointment_crud.get_all(db)
    return appointments[skip: skip + limit]


# Get by doctor
@router.get("/doctor/{doctor_id}")
def get_by_doctor(doctor_id: int, db: Session = Depends(get_db)):
    return appointment_crud.get_by_doctor(db, doctor_id)


# Get by patient
@router.get("/patient/{patient_id}")
def get_by_patient(patient_id: int, db: Session = Depends(get_db)):
    return appointment_crud.get_by_patient(db, patient_id)


# Cancel appointment
@router.patch("/{appointment_id}/cancel")
def cancel_appointment(appointment_id: int, db: Session = Depends(get_db)):
    appt = appointment_crud.cancel(db, appointment_id)
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
    return appt