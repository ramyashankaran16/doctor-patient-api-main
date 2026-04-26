from sqlalchemy.orm import Session
from app.models import Doctor

def create(db: Session, doctor_data):
    doctor = Doctor(**doctor_data.dict())
    db.add(doctor)
    db.commit()
    db.refresh(doctor)
    return doctor

def get_all(db: Session):
    return db.query(Doctor).all()

def get_by_id(db: Session, doctor_id: int):
    return db.query(Doctor).filter(Doctor.id == doctor_id).first()