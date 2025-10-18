# app/main.py
from fastapi import FastAPI, HTTPException, Depends, status
from app import models, schemas, crud
from app.database import engine
from app.deps import get_db
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio

app = FastAPI(title="College Microservice (FastAPI + SQLAlchemy async)")

# Create tables at startup (runs once)
# @app.on_event("startup")
# async def on_startup():
#     # create tables using the async engine sync runner
#     async with engine.begin() as conn:
#         await conn.run_sync(models.Base.metadata.create_all)

# Departments
@app.post("/departments", response_model=schemas.DepartmentRead, status_code=status.HTTP_201_CREATED)
async def create_department(payload: schemas.DepartmentCreate, db: AsyncSession = Depends(get_db)):
    try:
        dept = await crud.create_department(db, code=payload.code, name=payload.name)
        return dept
    except Exception as e:
        # simplify: raise 400 for duplicates etc.
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/departments", response_model=list[schemas.DepartmentRead])
async def list_departments(limit: int = 50, offset: int = 0, db: AsyncSession = Depends(get_db)):
    return await crud.get_departments(db, limit=limit, offset=offset)

@app.get("/departments/{dept_id}", response_model=schemas.DepartmentRead)
async def get_department(dept_id: str, db: AsyncSession = Depends(get_db)):
    import uuid
    try:
        uid = uuid.UUID(dept_id)
    except Exception:
        raise HTTPException(status_code=400, detail="invalid uuid")
    dept = await crud.get_department(db, uid)
    if not dept:
        raise HTTPException(status_code=404, detail="department not found")
    return dept