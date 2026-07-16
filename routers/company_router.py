from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.department import DepartmentCreate, DepartmentDetailResponse
from schemas.employee import EmployeeCreate, EmployeeResponse
from services import company_service

router = APIRouter()

@router.post("/departments", response_model=DepartmentDetailResponse, status_code=status.HTTP_201_CREATED)
def create_department(payload: DepartmentCreate, db: Session = Depends(get_db)):
    return company_service.create_department(db=db, payload=payload)

@router.get("/departments/{department_id}", response_model=DepartmentDetailResponse)
def get_department(department_id: int, db: Session = Depends(get_db)):
    return company_service.get_department_detail(db=db, department_id=department_id)

@router.post("/employees", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(payload: EmployeeCreate, db: Session = Depends(get_db)):
    return company_service.create_employee(db=db, payload=payload)