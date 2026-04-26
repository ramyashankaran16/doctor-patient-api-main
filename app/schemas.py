# schemas

from pydantic import BaseModel
from datetime import datetime

class DoctorCreate(BaseModel):
    name: str
    specialization: str

class PatientCreate(BaseModel):
    name: str
    age: int

class AppointmentCreate(BaseModel):
    doctor_id: int
    patient_id: int
    appointment_date: datetime