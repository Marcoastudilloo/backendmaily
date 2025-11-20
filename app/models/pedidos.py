from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cliente = Column(String(255), nullable=False)
    productos = Column(String(500), nullable=False)
    total = Column(Float, nullable=False)
