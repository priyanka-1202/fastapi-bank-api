from sqlalchemy import Column, String, Integer, ForeignKey, Numeric, DateTime, func
from database.connections import Base

class Account(Base):
    __tablename__ = "accounts"

    account_number = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    account_holder_name = Column(String, nullable=False)
    balance = Column(Numeric(12, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
  