from fastapi import APIRouter, HTTPException
from clients.auth import AuthClient

router = APIRouter()

# Instanciamos el cliente gRPC
auth_client = AuthClient()

@router.post("/register")
async def register(email: str, password: str, username: str):
    try:
        grpc_response = auth_client.register_user(email, password, username)
        
        # Traducimos el response gRPC a un diccionario Python (JSON)
        return {
            "id": grpc_response.user.id,
            "email": grpc_response.user.email,
            "username": grpc_response.user.username,
            "token": grpc_response.token
        }
    except grpc._channel._InactiveRpcError as e:
        # Si el servicio gRPC nos devuelve error (ej: email existe), lo lanzamos como HTTP 400
        raise HTTPException(status_code=400, detail=e.details())

@router.post("/login")
async def login(email: str, password: str):
    try:
        grpc_response = auth_client.login_user(email, password)
        
        return {
            "id": grpc_response.user.id,
            "email": grpc_response.user.email,
            "username": grpc_response.user.username,
            "token": grpc_response.token
        }
    except grpc._channel._InactiveRpcError as e:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")