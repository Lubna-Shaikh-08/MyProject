from fastapi import APIRouter, HTTPException
from app.models.employee import EmployeeCreate, EmployeeUpdate, EmployeeOut
from app.services.employee_service import (
    create_employee, list_employees, get_employee, update_employee, delete_employee
)

router = APIRouter(prefix="/api", tags=["Employees"])

@router.get("/employees", response_model=list[EmployeeOut])
def api_list():
    return list_employees()

@router.get("/employees/{emp_id}", response_model=EmployeeOut)
def api_get(emp_id: int):
    emp = get_employee(emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

@router.post("/employees", response_model=EmployeeOut)
def api_create(payload: EmployeeCreate):
    try:
        return create_employee(payload.name, payload.email, payload.department, payload.salary)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/employees/{emp_id}", response_model=EmployeeOut)
def api_update(emp_id: int, payload: EmployeeUpdate):
    if not get_employee(emp_id):
        raise HTTPException(status_code=404, detail="Employee not found")
    return update_employee(emp_id, payload.name, payload.department, payload.salary)

@router.delete("/employees/{emp_id}")
def api_delete(emp_id: int):
    ok = delete_employee(emp_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"deleted": True}