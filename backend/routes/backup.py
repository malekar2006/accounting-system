
from fastapi import APIRouter, Depends, HTTPException
from ..database import AsyncSessionLocal
from ..models import BackupConfig
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from sqlalchemy import select, update
from ..auth import require_role, get_current_user
from typing import Optional
import json
import os
from ..auto_backup import make_backup
from datetime import datetime

router = APIRouter()

class BackupSetIn(BaseModel):
    interval_minutes: int
    destination: str = "local"
    s3_bucket: Optional[str] = None
    s3_prefix: Optional[str] = None

@router.get("/config")
async def get_config(user = Depends(get_current_user)):
    async with AsyncSessionLocal() as session:
        q = await session.execute(select(BackupConfig).limit(1))
        cfg = q.scalars().first()
        if not cfg:
            return {"interval_minutes": 0, "destination":"local"}
        return {"interval_minutes": cfg.interval_minutes, "destination": cfg.destination, "s3_bucket": cfg.s3_bucket, "s3_prefix": cfg.s3_prefix, "last_run": cfg.last_run.isoformat() if cfg.last_run else None}

@router.post("/config")
async def set_config(payload: BackupSetIn, user = Depends(lambda: require_role("Admin"))):
    async with AsyncSessionLocal() as session:
        q = await session.execute(select(BackupConfig).limit(1))
        cfg = q.scalars().first()
        if not cfg:
            cfg = BackupConfig(interval_minutes=payload.interval_minutes, destination=payload.destination, s3_bucket=payload.s3_bucket, s3_prefix=payload.s3_prefix)
            session.add(cfg)
        else:
            cfg.interval_minutes = payload.interval_minutes
            cfg.destination = payload.destination
            cfg.s3_bucket = payload.s3_bucket
            cfg.s3_prefix = payload.s3_prefix
        await session.commit()
        return {"message":"saved"}

@router.post("/trigger")
async def trigger_backup(user = Depends(lambda: require_role("Admin"))):
    q = None
    async with AsyncSessionLocal() as session:
        q = await session.execute(select(BackupConfig).limit(1))
        cfg = q.scalars().first()
        destination = "local"
        s3_bucket = None
        s3_prefix = None
        if cfg:
            destination = cfg.destination
            s3_bucket = cfg.s3_bucket
            s3_prefix = cfg.s3_prefix
    res = make_backup(destination=destination, s3_bucket=s3_bucket, s3_prefix=s3_prefix)
    # update last_run
    async with AsyncSessionLocal() as session:
        q = await session.execute(select(BackupConfig).limit(1))
        cfg = q.scalars().first()
        if cfg:
            cfg.last_run = datetime.utcnow()
            session.add(cfg)
            await session.commit()
    if not res.get("ok"):
        raise HTTPException(status_code=500, detail=res.get("error"))
    return {"result": res}
