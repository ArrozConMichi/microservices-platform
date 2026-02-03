import os
import grpc
from protos import auth_pb2, auth_pb2_grpc

class AuthClient:
    """
    Cliente gRPC para hablar con el auth-service.
    Se conecta automáticamente a donde indiquen las variables de entorno.
    """
    def __init__(self): 
        # Si estamos en Docker, usa AUTH_SERVICE_HOST (auth-service)
        # Si estás en local con pytest/manual, usa localhost por defecto
        host = os.getenv("AUTH_SERVICE_HOST", "localhost")
        port = os.getenv("AUTH_SERVICE_PORT", "50051")
        
        print(f"🔌 Gateway conectando a Auth gRPC en: {host}:{port}")
        self.channel = grpc.insecure_channel(f'{host}:{port}')
        self.stub = auth_pb2_grpc.AuthServiceStub(self.channel)
        
    def register_user(self, email: str, password: str, username: str):
        request = auth_pb2.RegisterRequest(
            email=email,
            password=password,
            username=username
        )
        response = self.stub.Register(request)
        return response

    def login_user(self, email: str, password: str):
        request = auth_pb2.LoginRequest(
            email=email,
            password=password
        )
        response = self.stub.Login(request)
        return response