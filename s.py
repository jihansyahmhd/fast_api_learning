from fastapi import FastAPI, Depends, HTTPException
import uvicorn
from database import engine, Base, get_session
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy.ext.asyncio import AsyncSession
from schemas import UserCreate, UserRead
import crud

app = FastAPI(title="FastAPI + PostgreSQL (async SQLAlchemy)")

# Create tables at startup (safe for dev; in prod use Alembic migrations)
@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        # run_sync runs a synchronous function (create_all) using the async connection
        await conn.run_sync(Base.metadata.create_all)