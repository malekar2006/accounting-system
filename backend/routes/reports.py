
from fastapi import APIRouter, Depends
from ..database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from ..models import LedgerEntry, Account
from typing import List, Dict
from decimal import Decimal

router = APIRouter()

@router.get("/trial-balance")
async def trial_balance(session: AsyncSession = Depends(get_session)):
    # Sum debits and credits per account
    stmt = select(LedgerEntry.account_id, func.coalesce(func.sum(LedgerEntry.debit),0).label('debit'), func.coalesce(func.sum(LedgerEntry.credit),0).label('credit')).group_by(LedgerEntry.account_id)
    res = await session.execute(stmt)
    rows = res.all()
    accounts = {}
    for r in rows:
        acct = await session.get(Account, r[0])
        accounts[acct.code + " - " + acct.name] = {"debit": float(r[1] or 0), "credit": float(r[2] or 0)}
    return {"trial_balance": accounts}

@router.get("/balance-sheet")
async def balance_sheet(session: AsyncSession = Depends(get_session)):
    # Simple aggregation by account type
    stmt = select(Account.type, func.coalesce(func.sum(LedgerEntry.debit - LedgerEntry.credit),0)).select_from(LedgerEntry).join(Account, LedgerEntry.account_id==Account.id).group_by(Account.type)
    res = await session.execute(stmt)
    data = {r[0]: float(r[1] or 0) for r in res.all()}
    # Map to standard labels
    assets = data.get("Asset",0)
    liabilities = data.get("Liability",0)
    equity = data.get("Equity",0)
    return {"assets": assets, "liabilities": liabilities, "equity": equity, "by_type": data}

@router.get("/income-statement")
async def income_statement(session: AsyncSession = Depends(get_session)):
    # Revenue and Expense totals
    stmt = select(Account.type, func.coalesce(func.sum(LedgerEntry.credit - LedgerEntry.debit),0)).select_from(LedgerEntry).join(Account, LedgerEntry.account_id==Account.id).where(Account.type.in_(["Revenue","Expense"])).group_by(Account.type)
    res = await session.execute(stmt)
    data = {r[0]: float(r[1] or 0) for r in res.all()}
    revenue = data.get("Revenue",0)
    expense = data.get("Expense",0)
    profit = revenue - expense
    return {"revenue": revenue, "expense": expense, "profit": profit}
