import grpc
from fastapi import APIRouter, HTTPException
from clients.inventory import InventoryClient

router = APIRouter()

inventory_client = InventoryClient()

@router.post("/create")
async def create_product(name: str, price: float, stock: int):
    try:
        grpc_response = inventory_client.create_product(name, price, stock)
        
        return {
            "id": grpc_response.id,
            "name": grpc_response.name,
            "price": grpc_response.price,
            "stock": grpc_response.stock
        }
    except grpc._channel._InactiveRpcError as e:
        raise HTTPException(status_code=500, detail=e.details())