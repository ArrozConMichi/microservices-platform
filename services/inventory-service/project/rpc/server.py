import sys
from pathlib import Path

# Magic Path fix
BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR))

import os
import grpc
from concurrent import futures
from django.core.exceptions import ValidationError
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings")

import django
django.setup()

from protos import inventory_pb2
from protos import inventory_pb2_grpc
from inventory.models import Product

class InventoryServiceServicer(inventory_pb2_grpc.InventoryServiceServicer):

    def CreateProduct(self, request, context):
        product = Product.objects.create(
            name=request.name,
            price=request.price,
            stock=request.stock
        )
        return inventory_pb2.Product(
            id=product.id,
            name=product.name,
            price=product.price,
            stock=product.stock
        )

    def GetProduct(self, request, context):
        try:
            product = Product.objects.get(id=request.id)
            return inventory_pb2.Product(
                id=product.id,
                name=product.name,
                price=product.price,
                stock=product.stock
            )
        except Product.DoesNotExist:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Producto no encontrado")
            return inventory_pb2.Product()

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    inventory_pb2_grpc.add_InventoryServiceServicer_to_server(InventoryServiceServicer(), server)
    server.add_insecure_port('[::]:50052') # <--- PUERTO DIFERENTE (50052)
    print("📦 Inventory Service gRPC corriendo en el puerto 50052...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
