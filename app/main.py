# main

from fastapi import FastAPI
from app.db.DATABASE import Base, engine
from app.routers import doctor
from app.routers import patient
from app.routers import Appointment
from app.routers import auth

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hospital Production API")

app.include_router(doctor.router)
app.include_router(patient.router)
app.include_router(Appointment.router)
app.include_router(auth.router)


@app.get("/")
def home():
    return {"message": "Production API running"}


@app.get("/")
def home():
    logger.info("Home endpoint called")
    return {"message": "Production API running"}