from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from . import models, schemas, service
from .database import engine, get_db


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Healthcare Management API")

@app.post("/clinics", response_model=schemas.ClinicDetailResponse, status_code=status.HTTP_201_CREATED)
def create_clinic(clinic: schemas.ClinicCreate, db: Session = Depends(get_db)):
    return service.create_new_clinic(db, clinic)

@app.get("/clinics/{clinic_id}", response_model=schemas.ClinicDetailResponse, status_code=status.HTTP_200_OK)
def read_clinic(clinic_id: int, db: Session = Depends(get_db)):
    return service.get_clinic_by_id(db, clinic_id)

@app.patch("/doctors/{doctor_id}", response_model=schemas.DoctorBase, status_code=status.HTTP_200_OK)
def update_doctor(doctor_id: int, doctor: schemas.DoctorUpdate, db: Session = Depends(get_db)):
    return service.update_doctor_info(db, doctor_id, doctor)

@app.delete("/licenses/{license_id}", status_code=status.HTTP_200_OK)
def delete_license(license_id: int, db: Session = Depends(get_db)):
    return service.hard_delete_license(db, license_id)