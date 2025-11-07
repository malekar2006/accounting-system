
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from ..database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..models import Invoice, Customer

router = APIRouter()

class InvoiceIn(BaseModel):
    customer_id: int
    total: float
    currency: Optional[str] = "USD"
    notes: Optional[str] = None

class InvoiceOut(BaseModel):
    id: int
    customer_id: int
    total: float
    currency: str
    notes: Optional[str]

@router.post("/", response_model=InvoiceOut)
async def create_invoice(payload: InvoiceIn, session: AsyncSession = Depends(get_session)):
    invoice = Invoice(customer_id=payload.customer_id, total=payload.total, currency=payload.currency, notes=payload.notes)
    session.add(invoice)
    await session.commit()
    await session.refresh(invoice)
    return InvoiceOut.from_orm(invoice)

@router.get("/", response_model=List[InvoiceOut])
async def list_invoices(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Invoice).order_by(Invoice.date.desc()).limit(100))
    invoices = result.scalars().all()
    return [InvoiceOut.from_orm(i) for i in invoices]
