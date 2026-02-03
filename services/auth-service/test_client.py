import grpc
from protos import auth_pb2, auth_pb2_grpc

def run():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = auth_pb2_grpc.AuthServiceStub(channel)

        print("--- Test 1: Login Incorrecto ---")
        try:
            response = stub.Login(auth_pb2.LoginRequest(
                email="will@endeavour.com",
                password="wrongpassword"
            ))
            print("Esto no debería imprimirse")
        except grpc.RpcError as e:
            # Aquí capturamos el error limpio
            print(f"✅ Error capturado correctamente: {e.code()} - {e.details()}")
            # Debería decir PERMISSION_DENIED - Credenciales inválidas

        print("\n--- Test 2: Login Correcto ---")
        try:
            response = stub.Login(auth_pb2.LoginRequest(
                email="will@endeavour.com",
                password="supersecreto"
            ))
            print(f"✅ Login Exitoso!")
            print(f"Usuario: {response.user.username}")
            print(f"Token: {response.token}")
        except grpc.RpcError as e:
            print(f"Error: {e.details()}")

if __name__ == '__main__':
    run()