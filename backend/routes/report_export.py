
from fastapi import APIRouter, Depends, Response
from ..auth import get_current_user
from ..database import AsyncSessionLocal
from openpyxl import Workbook
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO
from sqlalchemy import select, func
from ..models import LedgerEntry, Account
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

@router.get("/trial-balance/excel")
async def export_trial_balance_excel(user = Depends(get_current_user)):
    async with AsyncSessionLocal() as session:
        stmt = select(LedgerEntry.account_id, func.coalesce(func.sum(LedgerEntry.debit),0).label('debit'), func.coalesce(func.sum(LedgerEntry.credit),0).label('credit')).group_by(LedgerEntry.account_id)
        res = await session.execute(stmt)
        rows = res.all()
        wb = Workbook()
        ws = wb.active
        ws.title = "Trial Balance"
        ws.append(["Account Code", "Account Name", "Debit", "Credit"])
        for r in rows:
            acct = await session.get(Account, r[0])
            ws.append([acct.code, acct.name, float(r[1] or 0), float(r[2] or 0)])
        stream = BytesIO()
        wb.save(stream)
        stream.seek(0)
        return Response(content=stream.read(), media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition":"attachment; filename=trial_balance.xlsx"})

@router.get("/trial-balance/pdf")
async def export_trial_balance_pdf(user = Depends(get_current_user)):
    async with AsyncSessionLocal() as session:
        stmt = select(LedgerEntry.account_id, func.coalesce(func.sum(LedgerEntry.debit),0).label('debit'), func.coalesce(func.sum(LedgerEntry.credit),0).label('credit')).group_by(LedgerEntry.account_id)
        res = await session.execute(stmt)
        rows = res.all()
        buffer = BytesIO()
        p = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        y = height - 50
        p.setFont("Helvetica-Bold", 14)
        p.drawString(50, y, "Trial Balance")
        y -= 30
        p.setFont("Helvetica", 10)
        p.drawString(50, y, "Account Code")
        p.drawString(200, y, "Account Name")
        p.drawString(400, y, "Debit")
        p.drawString(500, y, "Credit")
        y -= 20
        for r in rows:
            acct = await session.get(Account, r[0])
            p.drawString(50, y, str(acct.code))
            p.drawString(200, y, str(acct.name)[:25])
            p.drawString(400, y, str(float(r[1] or 0)))
            p.drawString(500, y, str(float(r[2] or 0)))
            y -= 15
            if y < 50:
                p.showPage()
                y = height - 50
        p.save()
        buffer.seek(0)
        return Response(content=buffer.read(), media_type="application/pdf", headers={"Content-Disposition":"attachment; filename=trial_balance.pdf"})
