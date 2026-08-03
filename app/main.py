from contextlib import asynccontextmanager

from fastapi import FastAPI

import app.models

from app.db.base import Base
from app.db.session import engine

from app.api.employee import router as employee_router
from app.api.shift import router as shift_router
from app.api.roster import router as roster_router
from app.api import roster_assignment
from app.api.leave import router as leave_router
from app.api import allocation


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI application.
    """

    Base.metadata.create_all(bind=engine)

    yield


app = FastAPI(
    title="Shift Allocation System",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "message": "Shift Allocation API Running"
    }


app.include_router(employee_router)

app.include_router(
    shift_router,
    prefix="/api/v1/shifts",
    tags=["Shift Management"],
)

app.include_router(roster_router)

app.include_router(roster_assignment.router)

app.include_router(employee_router)
app.include_router(shift_router)
app.include_router(roster_router)
app.include_router(leave_router)
app.include_router(leave_router)

app.include_router(
    allocation.router,
)