
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from ..database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import Account

router = APIRouter()

class AccountIn(BaseModel):
    code: str
    name: str
    type: str
    parent_id: Optional[int] = None
    is_postable: Optional[bool] = True

class AccountOut(BaseModel):
    id: int
    code: str
    name: str
    type: str
    parent_id: Optional[int]

@router.post("/", response_model=AccountOut)
async def create_account(payload: AccountIn, session: AsyncSession = Depends(get_session)):
    # basic validation
    q = await session.execute(select(Account).where(Account.code == payload.code))
    existing = q.scalars().first()
    if existing:
        raise HTTPException(status_code=400, detail="Account code already exists")
    acc = Account(code=payload.code, name=payload.name, type=payload.type, parent_id=payload.parent_id, is_postable=payload.is_postable)
    session.add(acc)
    await session.commit()
    await session.refresh(acc)
    return AccountOut.from_orm(acc)

@router.get("/", response_model=List[AccountOut])
async def list_accounts(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Account).order_by(Account.code))
    return [AccountOut.from_orm(a) for a in result.scalars().all()]
