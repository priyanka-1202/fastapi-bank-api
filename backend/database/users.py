from sqlalchemy import Column, String, Integer, DateTime, func
from database.connections import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    user_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, nullable=False, default="customer", server_default="customer")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)