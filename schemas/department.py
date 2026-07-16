from pydantic import BaseModel, ConfigDict, Field
from typing import List
from schemas.employee import EmployeeResponse

class DepartmentCreate(BaseModel):
    name: str
    status: str
    max_employees: int

class DepartmentDetailResponse(BaseModel):
    id: int
    name: str
    status: str
    max_employees: int
    employees: List[EmployeeResponse] = Field(default_factory=list)
    
    model_config = ConfigDict(from_attributes=True)