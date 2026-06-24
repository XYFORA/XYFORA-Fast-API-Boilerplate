from fastapi.exceptions import RequestValidationError;
from fastapi.middleware.cors import CORSMiddleware;
from fastapi.responses import JSONResponse;
from src.config.db import Base, engine;
from src.routes import test;
from fastapi import FastAPI;

Base.metadata.create_all(bind=engine);

app = FastAPI();

app = FastAPI(
    title="XYFORA FastAPI App Boilerplate",
    description="A clean and scalable FastAPI boilerplate with SQLAlchemy and PostgreSQL for building modern REST APIs.",
    version="1.0.0"
);

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
);

app.include_router(test.router, prefix="/api");

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):

    errors = {};

    for error in exc.errors():

        field = error["loc"][-1];

        errors[field] = error["msg"];

    return JSONResponse(
        status_code=422,
        content={
            "message": "Validation Error",
            "errors": errors
        }
    );