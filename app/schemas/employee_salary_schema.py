from pydantic import BaseModel, Field
from typing import Optional, Literal

class EmployeeSalary(BaseModel):
    employee_id: str = Field(..., description= "This is the unique identifier for the employee")
    name: str = Field(..., description = "This is the name of the employee",example= "James Bond")
    project: Literal["Project A", "Project B", "Project C"] = Field(..., description = "This is the project assigned to the employee")
    department : Optional[str] = Field(None, description = "This is the department of the employee", example="IT")
    salary: float = Field(...,description= "This is the salary of the employee", example= 50000.0)
    currency: Optional[Literal["INR","USD","EUR"]]= Field("INR", description="This is the currency of the salary of the employee", examples= ["INR","USD","EUR"])
    bonus: Optional[float] = Field(0.0, description= "This is the bonus of the employee", example= 5000.0)  
    

class updateEmployeeSalary(BaseModel):
    name: Optional[str] = Field(None, description = "This is the name of the employee",example= "James Bond")
    project: Optional[Literal["Project A", "Project B", "Project C"]] = Field(None, description = "This is the project assigned to the employee")
    department : Optional[str] = Field(None, description = "This is the department of the employee", example="IT")
    salary: Optional[float] = Field(None,description= "This is the salary of the employee", example= 50000.0)
    currency: Optional[Literal["INR","USD","EUR"]]= Field(None, description="This is the currency of the salary of the employee", examples= ["INR","USD","EUR"])
    bonus: Optional[float] = Field(None, description= "This is the bonus of the employee", example= 5000.0)
       