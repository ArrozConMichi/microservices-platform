FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar protoc
RUN apt-get update && apt-get install -y protobuf-compiler

# Dependencias
COPY services/auth-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar Contratos Proto (desde la raíz del proyecto)
COPY proto/ proto/

# Copiar código Auth Service
COPY services/auth-service/ .

# Generar archivos python gRPC
RUN python -m grpc_tools.protoc \
    -I./proto \
    --python_out=protos \
    --grpc_python_out=protos \
    ./proto/auth.proto ./proto/common.proto && \
    sed -i 's/^import common_pb2/from . import common_pb2/g' protos/auth_pb2.py && \
    sed -i 's/^import auth_pb2/from . import auth_pb2/g' protos/auth_pb2_grpc.py

EXPOSE 50051

# Ejecutar migraciones y luego arrancar servidor (esto también faltaba)
CMD ["sh", "-c", "python manage.py migrate && python project/rpc/server.py"]