from sqlalchemy import Column, Integer, String
from database import Base  # import Base from your database.py

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True)
    password = Column(String(255))
    device_id = Column(String(255))
