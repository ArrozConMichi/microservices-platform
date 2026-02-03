import sys
from pathlib import Path

# Necesitamos subir 3 niveles desde este archivo para llegar a la raíz de 'auth-service'
# server.py -> rpc -> project -> auth-service
BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR))
# ---------------------
import os
import grpc
from concurrent import futures
from django.core.exceptions import ValidationError

# --- CONFIGURACIÓN MANUAL DE DJANGO ---
# Esto es CRUCIAL. Como corremos este archivo aislado, Django no sabe nada de settings.
# Debemos configurarlo antes de importar cualquier modelo de Django.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings")

import django
django.setup()

# --- IMPORTS DESPUÉS DE DJANGO.SETUP ---
from protos import auth_pb2
from protos import auth_pb2_grpc
from users.services import create_user_service, login_user_service

class AuthServiceServicer(auth_pb2_grpc.AuthServiceServicer):
    """
    Implementa los métodos definidos en proto/auth.proto
    """

    def Register(self, request, context):
        try:
            # Llamamos a nuestra lógica de negocio de Django
            user = create_user_service(request.email, request.password, request.username)
            
            # Retornamos la respuesta estructurada según el .proto
            return auth_pb2.AuthResponse(
                token="fake-jwt-token", # Lo haremos real en el futuro
                user=auth_pb2.UserResponse(
                    id=user.id,
                    email=user.email,
                    username=user.username,
                    is_active=user.is_active
                )
            )
        except ValidationError as e:
            # Si falla la lógica, devolvemos error gRPC
            context.set_code(grpc.StatusCode.ALREADY_EXISTS)
            context.set_details(str(e))
            return auth_pb2.AuthResponse()

    def Login(self, request, context):
        try:
            # Intentamos loguear con el email y password que llegaron del .proto
            user = login_user_service(request.email, request.password)
            
            return auth_pb2.AuthResponse(
                token="fake-jwt-para-login", # En el futuro pondremos JWT real
                user=auth_pb2.UserResponse(
                    id=user.id,
                    email=user.email,
                    username=user.username,
                    is_active=user.is_active
                )
            )
        except ValidationError as e:
            # Usamos el código dePermiso Denegado para credenciales inválidas
            context.set_code(grpc.StatusCode.PERMISSION_DENIED)
            context.set_details(str(e))
            return auth_pb2.AuthResponse()

    def VerifyToken(self, request, context):
        # Pendiente para el próximo paso
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        return auth_pb2.UserResponse()

def serve():
    # Creamos el servidor gRPC con un pool de hilos
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    
    # Enlazamos la implementación con el servidor
    auth_pb2_grpc.add_AuthServiceServicer_to_server(AuthServiceServicer(), server)
    
    # Escuchamos en el puerto 50051 (IPv6 '::' escucha en todas las interfaces)
    server.add_insecure_port('[::]:50051')
    
    print("🚀 Auth Service gRPC corriendo en el puerto 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()