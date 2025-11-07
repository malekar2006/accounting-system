
from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, Text, Boolean
from sqlalchemy.sql import func
from .database import Base
from sqlalchemy.orm import relationship

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(150), unique=True, nullable=False, index=True)
    full_name = Column(String(255), nullable=True)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False, default="Clerk")  # Admin, Accountant, Clerk
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class BackupConfig(Base):
    __tablename__ = "backup_config"
    id = Column(Integer, primary_key=True, index=True)
    # interval minutes (int), 0 means disabled
    interval_minutes = Column(Integer, default=0)
    destination = Column(String(255), default="local")  # local or s3
    s3_bucket = Column(String(255), nullable=True)
    s3_prefix = Column(String(255), nullable=True)
    last_run = Column(DateTime(timezone=True), nullable=True)

class Account(Base):
    __tablename__ = "accounts"
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False)  # e.g., 1000, 2000
    name = Column(String(255), nullable=False)
    type = Column(String(50), nullable=False)  # Asset, Liability, Equity, Revenue, Expense
    parent_id = Column(Integer, ForeignKey("accounts.id"), nullable=True)
    is_postable = Column(Boolean, default=True)
    parent = relationship("Account", remote_side=[id])

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())
    total = Column(Numeric(18,2), nullable=False)
    currency = Column(String(10), default="USD")
    notes = Column(Text, nullable=True)

class JournalEntry(Base):
    __tablename__ = "journal_entries"
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime(timezone=True), server_default=func.now())
    description = Column(Text)
    posted = Column(Boolean, default=False)
    lines = Column(Text, nullable=False)  # store JSON string list of lines

class LedgerEntry(Base):
    __tablename__ = "ledger_entries"
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    journal_id = Column(Integer, ForeignKey("journal_entries.id"), nullable=True)
    date = Column(DateTime(timezone=True), server_default=func.now())
    debit = Column(Numeric(18,2), default=0)
    credit = Column(Numeric(18,2), default=0)
    ref = Column(String(255), nullable=True)
