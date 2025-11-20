from pydantic import BaseModel

class PedidoBase(BaseModel):
    cliente: str
    productos: str
    total: float

class PedidoOut(PedidoBase):
    id: int

    class Config:
        from_attributes = True
