from fastapi import FastAPI

from app.api.employee import router as employee_router
from app.data.seed import seed_employees

seed_employees()

app = FastAPI(
    title="Shift Allocation System",
    version="1.0.0"
)

app.include_router(employee_router)


@app.get("/")
def root():
    return {
        "message": "Shift Allocation API Running"
    }

