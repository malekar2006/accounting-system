
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from ..database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from ..models import JournalEntry, LedgerEntry, Account
import json
from sqlalchemy import select, update

router = APIRouter()

class JournalLine(BaseModel):
    account_id: int
    debit: float = 0.0
    credit: float = 0.0
    ref: Optional[str] = None

class JournalIn(BaseModel):
    description: str
    date: Optional[str] = None
    lines: List[JournalLine]

@router.post("/entries")
async def create_journal_entry(payload: JournalIn, session: AsyncSession = Depends(get_session)):
    # validate lines and accounts exist
    if not payload.lines or len(payload.lines) == 0:
        raise HTTPException(status_code=400, detail="No journal lines provided")
    total_debit = sum([l.debit for l in payload.lines])
    total_credit = sum([l.credit for l in payload.lines])
    if round(total_debit - total_credit, 2) != 0:
        raise HTTPException(status_code=400, detail=f"Debits and credits not balanced (debit={total_debit}, credit={total_credit})")
    # store lines as JSON
    lines_json = json.dumps([l.dict() for l in payload.lines])
    je = JournalEntry(description=payload.description, lines=lines_json)
    session.add(je)
    await session.commit()
    await session.refresh(je)
    return {"id": je.id, "message": "Journal entry created (not posted). Use /post to post to ledger."}

@router.get("/recent")
async def recent_journals(limit: int = 20, session: AsyncSession = Depends(get_session)):
    stmt = select(JournalEntry).order_by(JournalEntry.date.desc()).limit(limit)
    res = await session.execute(stmt)
    items = res.scalars().all()
    out = []
    for it in items:
        out.append({"id": it.id, "description": it.description, "date": it.date.isoformat(), "posted": bool(it.posted)})
    return {"recent": out}

@router.post("/post/{journal_id}")
async def post_journal(journal_id: int, session: AsyncSession = Depends(get_session)):
    # Load journal entry
    q = await session.execute(select(JournalEntry).where(JournalEntry.id == journal_id))
    je = q.scalars().first()
    if not je:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    if je.posted:
        raise HTTPException(status_code=400, detail="Already posted")
    lines = json.loads(je.lines)
    # Create ledger entries
    for l in lines:
        # verify account
        q2 = await session.execute(select(Account).where(Account.id == l["account_id"]))
        account = q2.scalars().first()
        if not account:
            raise HTTPException(status_code=404, detail=f"Account {l['account_id']} not found")
        le = LedgerEntry(account_id=l["account_id"], journal_id=je.id, debit=l.get("debit",0), credit=l.get("credit",0), ref=l.get("ref"))
        session.add(le)
    # mark posted
    je.posted = True
    session.add(je)
    await session.commit()
    return {"message":"Journal posted to ledger", "journal_id": je.id}
