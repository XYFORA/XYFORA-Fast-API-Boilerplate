from fastapi import APIRouter, Depends, HTTPException;
from src.schemas.test import TestSchema;
from sqlalchemy.orm import Session;
from src.models.test import Test;
from src.config.db import getDB;

router = APIRouter(prefix="/test", tags=["Test API"]);

@router.get("/")
def index(db: Session = Depends(getDB)):

    tests = (
        db.query(Test)
        .order_by(Test.created.desc())
        .all()
    );

    return tests;

@router.post("/")
def store(
    payload: TestSchema,
    db: Session = Depends(getDB)
):

    if not payload.data or not payload.data.strip():
        raise HTTPException(
            status_code=400,
            detail="Data Is Required"
        );

    test = Test(data=payload.data);

    db.add(test);

    db.commit();

    db.refresh(test);

    return { "message": "Test Created", "test": test };