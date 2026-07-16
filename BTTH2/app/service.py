from sqlalchemy.orm import Session
from fastapi import HTTPException
from . import models, schemas

def create_new_clinic(db: Session, clinic_data: schemas.ClinicCreate):
    try:
        new_clinic = models.Clinic(**clinic_data.model_dump())
        db.add(new_clinic)
        db.commit()
        db.refresh(new_clinic)
        return new_clinic
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Lỗi hệ thống: {str(e)}")

def get_clinic_by_id(db: Session, clinic_id: int):
    clinic = db.query(models.Clinic).filter(models.Clinic.id == clinic_id).first()
    if not clinic:
        raise HTTPException(status_code=404, detail="Không tìm thấy Phòng khám/Chuyên khoa")
    return clinic

def update_doctor_info(db: Session, doctor_id: int, doctor_data: schemas.DoctorUpdate):
    db_doctor = db.query(models.Doctor).filter(models.Doctor.id == doctor_id).first()
    if not db_doctor:
        raise HTTPException(status_code=404, detail="Không tìm thấy Bác sĩ")
    
    try:
        update_data = doctor_data.model_dump(exclude_unset=True)
        
        for key, value in update_data.items():
            setattr(db_doctor, key, value)
            
        db.commit()
        db.refresh(db_doctor)
        return db_doctor
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Lỗi hệ thống: {str(e)}")

def hard_delete_license(db: Session, license_id: int):
    db_license = db.query(models.License).filter(models.License.id == license_id).first()
    if not db_license:
        raise HTTPException(status_code=404, detail="Không tìm thấy Chứng chỉ hành nghề")
        
    try:
        db.delete(db_license)
        db.commit()
        return {"message": "Đã xóa vĩnh viễn chứng chỉ hành nghề thành công"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Lỗi hệ thống: {str(e)}")