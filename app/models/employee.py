from pydantic import BaseModel, EmailStr, Field

# ✅ Required: a class representing Employee with attributes + methods
class Employee:
    def __init__(self, name: str, email: str, department: str, salary: float, emp_id: int | None = None):
        self.id = emp_id
        self.name = name
        self.email = email
        self.department = department
        self.salary = salary

    def give_hike(self, percent: float):
        self.salary = float(self.salary) + (float(self.salary) * percent / 100)

# ✅ Request models (Create / Update)
class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    department: str = Field(min_length=2, max_length=60)
    salary: float = Field(gt=0)

class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    department: str | None = Field(default=None, min_length=2, max_length=60)
    salary: float | None = Field(default=None, gt=0)

# ✅ Response model
class EmployeeOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    department: str
    salary: float