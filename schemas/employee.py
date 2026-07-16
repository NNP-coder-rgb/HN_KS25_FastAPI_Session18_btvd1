from pydantic import BaseModel, ConfigDict

class EmployeeCreate(BaseModel):
    employee_code: str
    full_name: str
    department_id: int

class EmployeeResponse(BaseModel):
    id: int
    employee_code: str
    full_name: str
    department_id: int
    
    model_config = ConfigDict(from_attributes=True)