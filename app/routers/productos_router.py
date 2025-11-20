# app/routers/productos_router.py
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.productos import Producto
from app.schemas.producto_schema import ProductoBase, ProductoOut
import shutil
import os

router = APIRouter(prefix="/productos", tags=["Productos"])

# Carpeta donde Next.js sirve imágenes
NEXT_PUBLIC_IMAGES_DIR = "../frontend/public/images"  # Ajusta según la ruta real desde FastAPI
os.makedirs(NEXT_PUBLIC_IMAGES_DIR, exist_ok=True)

# Dependencia para obtener DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Obtener todos los productos
@router.get("/", response_model=list[ProductoOut])
def get_productos(db: Session = Depends(get_db)):
    productos = db.query(Producto).all()
    return productos  # Ahora solo se devuelve el nombre de la imagen

# Crear producto
@router.post("/", response_model=ProductoOut)
async def create_producto(
    name: str = Form(...),
    price: float = Form(...),
    category: str = Form(...),
    stock: int = Form(...),
    image_file: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    image_filename = None
    if image_file:
        image_filename = image_file.filename
        file_path = os.path.join(NEXT_PUBLIC_IMAGES_DIR, image_filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(image_file.file, buffer)

    nuevo = Producto(
        name=name,
        price=price,
        category=category,
        stock=stock,
        image=image_filename
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

# Actualizar producto
@router.put("/{producto_id}", response_model=ProductoOut)
async def actualizar_producto(
    producto_id: int,
    name: str = Form(...),
    price: float = Form(...),
    category: str = Form(...),
    stock: int = Form(...),
    image_file: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    db_producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    db_producto.name = name
    db_producto.price = price
    db_producto.category = category
    db_producto.stock = stock

    if image_file:
        image_filename = image_file.filename
        file_path = os.path.join(NEXT_PUBLIC_IMAGES_DIR, image_filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(image_file.file, buffer)
        db_producto.image = image_filename

    db.commit()
    db.refresh(db_producto)
    return db_producto

# Eliminar producto
@router.delete("/{producto_id}")
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    db_producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if not db_producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    # Eliminar imagen física si existe
    if db_producto.image:
        try:
            os.remove(os.path.join(NEXT_PUBLIC_IMAGES_DIR, db_producto.image))
        except FileNotFoundError:
            pass

    db.delete(db_producto)
    db.commit()
    return {"message": "Producto eliminado correctamente"}
