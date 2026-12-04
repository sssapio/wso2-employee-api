
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Employee Management API",
    description="A simple REST API for managing employees",
    version="1.0.0"
)

employees = [
    {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "department": "Engineering"
    },
    {
        "id": 2,
        "name": "Jane Doe",
        "email": "jane@example.com",
        "department": "Finance"
    },
    {
        "id": 3,
        "name": "Michael Smith",
        "email": "michael@example.com",
        "department": "Marketing"
    }
]


@app.get("/employees")
def get_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
