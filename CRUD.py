# CRUD

from sqlalchemy.orm import Session
from app.models import Appointment

def create(db: Session, data):
    appointment = Appointment(**data.dict())
    db.add(appointment)
    db.commit()
    db.refresh(appointment)
    return appointment


from sqlalchemy.orm import Session
from app.models import Doctor
from app.schemas import DoctorCreate



def create(db: Session, doctor: DoctorCreate):
    db_doctor = Doctor(**doctor.dict())
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor


def get_all(db: Session):
    return db.query(Doctor).all()


def get_by_id(db: Session, doctor_id: int):
    return db.query(Doctor).filter(Doctor.id == doctor_id).first()


def update(db: Session, doctor_id: int, doctor_data):
    doc = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doc:
        return None

    for key, value in doctor_data.dict().items():
        setattr(doc, key, value)

    db.commit()
    db.refresh(doc)
    return doc


def delete(db: Session, doctor_id: int):
    doc = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doc:
        return None

    db.delete(doc)
    db.commit()
    return doc


def get_by_specialization(db: Session, specialization: str):
    return db.query(Doctor).filter(Doctor.specialization == specialization).all()


def toggle_active(db: Session, doctor_id: int):
    doc = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doc:
        return None

    doc.is_active = not doc.is_active
    db.commit()
    db.refresh(doc)
    return doc

from sqlalchemy.orm import Session
from app.models import Patient
from app.schemas import PatientCreate    

def create(db: Session, patient: PatientCreate):
    db_patient = Patient(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


def get_all(db: Session):
    return db.query(Patient).all()


def get_by_id(db: Session, patient_id: int):
    return db.query(Patient).filter(Patient.id == patient_id).first()


def update(db: Session, patient_id: int, patient_data):
    p = db.query(Patient).filter(Patient.id == patient_id).first()
    if not p:
        return None

    for key, value in patient_data.dict().items():
        setattr(p, key, value)

    db.commit()
    db.refresh(p)
    return p


def delete(db: Session, patient_id: int):
    p = db.query(Patient).filter(Patient.id == patient_id).first()
    if not p:
        return None

    db.delete(p)
    db.commit()
    return p


def search(db: Session, query: str):
    return db.query(Patient).filter(
        (Patient.name.contains(query)) |
        (Patient.phone.contains(query))
    ).all()