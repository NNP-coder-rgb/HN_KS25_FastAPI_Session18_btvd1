from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.department import Department
from models.employee import Employee
from schemas.department import DepartmentCreate
from schemas.employee import EmployeeCreate

def create_department(db: Session, payload: DepartmentCreate):
    department = Department(
        name=payload.name,
        status=payload.status,
        max_employees=payload.max_employees
    )
    db.add(department)
    db.commit()
    db.refresh(department)
    return department

def get_department_detail(db: Session, department_id: int):
    department = db.query(Department).filter(Department.id == department_id).first()
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Phòng ban không tồn tại"
        )
    return department

def create_employee(db: Session, payload: EmployeeCreate):
    department = db.query(Department).filter(Department.id == payload.department_id).first()
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Phòng ban không tồn tại"
        )

    if department.status == "INACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phòng ban đã ngừng hoạt động"
        )

    duplicate_employee = db.query(Employee).filter(
        Employee.employee_code == payload.employee_code
    ).first()
    if duplicate_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã nhân viên đã tồn tại"
        )

    current_count = db.query(Employee).filter(
        Employee.department_id == payload.department_id
    ).count()
    if current_count >= department.max_employees:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phòng ban đã đủ nhân viên"
        )

    employee = Employee(
        employee_code=payload.employee_code,
        full_name=payload.full_name,
        department_id=payload.department_id
    )
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee