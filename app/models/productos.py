# app/models/productos.py
from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)
    category = Column(String(100), nullable=False)
    image = Column(String(255), nullable=True)  # Guardamos solo el nombre del archivo
    stock = Column(Integer, nullable=False)
