
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import invoices, journal, agent, reports, accounts, auth, backup, report_export
import asyncio

app = FastAPI(title="النظام المحاسبي المتكامل - سفريات وسياحة")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(invoices.router, prefix="/api/invoices", tags=["invoices"])
app.include_router(accounts.router, prefix="/api/accounts", tags=["accounts"])
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(journal.router, prefix="/api/journal", tags=["journal"])
app.include_router(reports.router, prefix="/api/reports", tags=["reports"])
app.include_router(agent.router, prefix="/api/agent", tags=["agent"])

@app.get("/")
async def root():
    return {"message": "النظام المحاسبي المتكامل - backend running"}
