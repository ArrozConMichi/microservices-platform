import os
import grpc
from protos import inventory_pb2, inventory_pb2_grpc

class InventoryClient:
    def __init__(self): 
        host = os.getenv("INVENTORY_SERVICE_HOST", "localhost")
        port = os.getenv("INVENTORY_SERVICE_PORT", "50052")
        
        print(f"📦 Gateway conectando a Inventory gRPC en: {host}:{port}")
        self.channel = grpc.insecure_channel(f'{host}:{port}')
        self.stub = inventory_pb2_grpc.InventoryServiceStub(self.channel)
        
    def create_product(self, name: str, price: float, stock: int):
        request = inventory_pb2.CreateProductRequest(
            name=name,
            price=price,
            stock=stock
        )
        response = self.stub.CreateProduct(request)
        return response