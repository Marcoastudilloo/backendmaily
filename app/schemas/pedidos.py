from pydantic import BaseModel

class PedidoBase(BaseModel):
    cliente: str
    productos: str
    total: float

class PedidoCreate(PedidoBase):
    pass

class PedidoOut(PedidoBase):
    id: int

    class Config:
        from_attributes = True  # reemplaza orm_mode en Pydantic v2
