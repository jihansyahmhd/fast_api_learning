# app/crud.py
from sqlalchemy import select, update, delete
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from app import models
from typing import List, Optional
import uuid

async def create_department(db: AsyncSession, code: str, name: str) -> models.Department:
    dept = models.Department(code=code, name=name)
    db.add(dept)
    await db.flush()
    return dept

async def get_departments(db: AsyncSession, limit: int = 100, offset: int = 0) -> List[models.Department]:
    q = await db.execute(select(models.Department).limit(limit).offset(offset))
    return q.scalars().all()

async def get_department(db: AsyncSession, id: uuid.UUID) -> Optional[models.Department]:
    q = await db.execute(select(models.Department).where(models.Department.id == id))
    return q.scalars().first()

async def update_department(db: AsyncSession, instance: models.Department, *, code: str = None, name: str = None):
    if code is not None:
        instance.code = code
    if name is not None:
        instance.name = name
    db.add(instance)
    await db.flush()
    return instance

async def delete_department(db: AsyncSession, instance: models.Department):
    await db.delete(instance)
    await db.flush()