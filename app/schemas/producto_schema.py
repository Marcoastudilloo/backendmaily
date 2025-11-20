from pydantic import BaseModel
from typing import Optional

class ProductoBase(BaseModel):
    name: str
    price: float
    category: str
    image: Optional[bytes]  # BLOB puede ser None
    stock: int

class ProductoOut(ProductoBase):
    id: int

    class Config:
        from_attributes = True  # Reemplaza orm_mode en Pydantic V2
