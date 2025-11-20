from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # <-- IMPORTAR CORS
from app.routers.pedido_router import router as pedidos_router
from app.routers.productos_router import router as productos_router
from app.database import Base, engine
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="API de Pedidos y Productos")

app.mount("/static", StaticFiles(directory="static"), name="static")

# Crear tablas automáticamente
Base.metadata.create_all(bind=engine)

# Habilitar CORS para tu frontend Next.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # o ["*"] mientras pruebas localmente
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# Registrar rutas
app.include_router(pedidos_router)
app.include_router(productos_router)

@app.get("/")
def root():
    return {"message": "API de pedidos lista 🔥"}
