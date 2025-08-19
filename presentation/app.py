from fastapi import FastAPI

# Importa los routers de los endpoints que has creado
from src.presentation.api.endpoints import user_types

# Crea la instancia de la aplicación FastAPI y la asigna a la variable 'app'
# La variable tiene que llamarse 'app' para que Uvicorn la encuentre
app = FastAPI(
    title="API de Gestión de Riego",
    description="Una API para gestionar tipos de usuario y reglas de acceso.",
    version="1.0.0",
)

# Incluye los routers en tu aplicación
app.include_router(user_types.router, prefix="/api/v1/user_types", tags=["Tipos de Usuario"])

@app.get("/")
def read_root():
    return {"message": "¡API de gestión de riego en marcha!"}