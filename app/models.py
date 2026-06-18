from sqlalchemy import Column, Integer, String
from app.db import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    role = Column(String)