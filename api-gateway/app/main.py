from fastapi import FastAPI
from app.api.v1.endpoints import auth
from app.api.v1.endpoints import inventory

app = FastAPI(title="Microservices Platform Gateway", version="1.0.0")

# Incluir rutas
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(inventory.router, prefix="/api/v1/inventory", tags=["inventory"])

@app.get("/")
def root():
    return {"message": "API Gateway corriendo"}