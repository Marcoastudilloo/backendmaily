from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.pedidos import Pedido
from app.schemas.pedidos import PedidoBase, PedidoOut

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

# Dependencia para obtener DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Crear un pedido
@router.post("/", response_model=PedidoOut)
def crear_pedido(pedido: PedidoBase, db: Session = Depends(get_db)):
    nuevo = Pedido(
        cliente=pedido.cliente,
        productos=pedido.productos,
        total=pedido.total,
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

# Obtener todos los pedidos
@router.get("/", response_model=list[PedidoOut])
def obtener_pedidos(db: Session = Depends(get_db)):
    return db.query(Pedido).all()

# Obtener un pedido por ID
@router.get("/{pedido_id}", response_model=PedidoOut)
def obtener_pedido(pedido_id: int, db: Session = Depends(get_db)):
    return db.query(Pedido).filter(Pedido.id == pedido_id).first()

# Eliminar pedido
@router.delete("/{pedido_id}")
def eliminar_pedido(pedido_id: int, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()
    if pedido is None:
        return {"error": "Pedido no encontrado"}

    db.delete(pedido)
    db.commit()
    return {"message": "Pedido eliminado correctamente"}
