from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine
from app.models import user
from app.models.task import Task
from app.routes.auth import router as auth_router
from app.routes.protected import router as protected_router
from app.routes.tasks import router as task_router
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from app.core.exceptions import (
    http_exception_handler,
    validation_exception_handler
)

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)


@app.get("/")
def health_check():
    try:
        with engine.connect() as connection:
            return {"message": "Database connected successfully"}
    except Exception as e:
        return {"error": str(e)}

app.include_router(auth_router, prefix="/api/v1/auth", tags=["Auth"])
app.include_router(protected_router, prefix="/api/v1/protected", tags=["Protected"])
app.include_router(task_router, prefix="/api/v1/tasks", tags=["Tasks"])