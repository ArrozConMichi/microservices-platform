FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y protobuf-compiler

COPY services/inventory-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY proto/ proto/
COPY services/inventory-service/ .

# Copiar código Inventory Service
COPY services/inventory-service/ .

# Genera el archivo de migración (0001_initial.py) necesario para crear la tabla
RUN python manage.py makemigrations inventory

RUN python -m grpc_tools.protoc \
    -I./proto \
    --python_out=protos \
    --grpc_python_out=protos \
    ./proto/inventory.proto ./proto/common.proto && \
    sed -i 's/^import common_pb2/from . import common_pb2/g' protos/inventory_pb2.py && \
    sed -i 's/^import inventory_pb2/from . import inventory_pb2/g' protos/inventory_pb2_grpc.py

EXPOSE 50052

CMD ["sh", "-c", "python manage.py migrate && python project/rpc/server.py"]