FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y protobuf-compiler

COPY api-gateway/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código y protos fuente
COPY proto/ proto/
COPY api-gateway/app app/
COPY api-gateway/clients clients/

# Crear paquete protos
RUN mkdir -p protos
RUN touch protos/__init__.py

# GENERAR protos 
RUN python -m grpc_tools.protoc \
    -I./proto \
    --python_out=protos \
    --grpc_python_out=protos \
    ./proto/auth.proto \
    ./proto/common.proto \
    ./proto/inventory.proto

# Imports en *_pb2_grpc.py
RUN find ./protos -name "*_pb2_grpc.py" -exec \
    sed -i 's/^import \(.*\)_pb2/from . import \1_pb2/g' {} +

# Imports en *_pb2.py
RUN find ./protos -name "*_pb2.py" -exec \
    sed -i 's/^import \(.*\)_pb2/from . import \1_pb2/g' {} +

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
