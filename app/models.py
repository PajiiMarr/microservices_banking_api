from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from datetime import datetime
from .database import Base

class Account(Base):
    __tablename__ = "accounts"
    id = Column(Integer, primary_key=True, index=True)
    owner = Column(String, nullable=False)
    balance = Column(Float, default=0.0)

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    from_account = Column(Integer, ForeignKey("accounts.id"))
    to_account = Column(Integer, ForeignKey("accounts.id"))
    amount = Column(Float, nullable=False)
    flagged = Column(Integer, default=0)  # 1 if fraud check flagged
    created_at = Column(DateTime, default=datetime.utcnow)