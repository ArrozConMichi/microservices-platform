# Microservices Platform
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/python-3.13-blue.svg?logo=python&logoColor=white)

Una arquitectura base de microservicios moderna. Utiliza Python como núcleo, separando la lógica de negocio (Django) de la exposición (FastAPI) y comunicando todo internamente mediante gRPC.

# Arquitectura 
- Orquestación: Docker Compose
- Backend: Django 5.1+ 
- Gateway: FastAPI 
- Comunicación: gRPC / Protocol Buffers

# Descripción 
Este proyecto demuestra un diseño escalable donde cada dominio (Autenticación, Inventario, etc.) es un servicio independiente con su propia base de datos. 
El mundo exterior solo interactúa con un API Gateway REST, el cual traduce las peticiones a protocolo gRPC binario para los servicios internos.

## ¿Por qué esta arquitectura?
1. Independencia de Datos: El servicio de Auth puede caer sin afectar la consulta de Inventario.
2. Rendimiento: gRPC es más ligero y rápido que REST para comunicación entre servicios internos.
3. Seguridad de Tipos: Protocol Buffers asegura que los contratos entre servicios estén definidos estrictamente.

# Stack Tecnológico
- Lenguaje: Python 3.13
- Servicios Core: Django (Auth, Inventory, Users)
- API Gateway: FastAPI (Uvicorn)
- Base de Datos: PostgreSQL (Docker)
- Protocolo: gRPC (Google Remote Procedure Call)
- Serialización: Protocol Buffers (.proto)
- Orquestación: Docker & Docker Compos

# Requisitos
- Docker
- Docker Compose
### Instalación y Ejecución
1. Clonar el repositorio:
* `git clone https://github.com/tu-usuario/microservices-platform.git`
* `cd microservices-platform`
2. Levantar Sistema:
  * Este comando descargará las imágenes, compilará los servicios, iniciará las bases de datos y ejecutará las migraciones automáticamente: `docker compose up --build`
3. Acceder a la documentación de la API:
* Una vez que veas los logs en la terminal confirmando que los servicios están corriendo, abre tu navegador en: `http://localhost:8000/docs`

# Uso
### Crear un Usuario (Auth Service)
1. En la interfaz Swagger, abre POST /api/v1/auth/register.
2. Envía los datos JSON.
3. El Gateway traduce a gRPC, el servicio Auth guarda en PostgreSQL y devuelve un token (simulado).

### Crear un Producto (Inventory Service)
1. En la interfaz Swagger, abre POST /api/v1/inventory/create.
2. Envía `name`, `price`, `stock`.
3. El Gateway comunica con el Inventory Service vía gRPC en el puerto 50052.

### Características Clave
1. Schema-First Design: Los archivos .proto se definen antes que el código, asegurando contratos sólidos.
2. Headless Django: Los servicios Django no sirven HTML ni admin web tradicional, solo responden peticiones gRPC.
3. Orquestación Saludable: Docker Compose configura healthchecks para asegurar que las bases de datos inicien antes de los servicios.
4. Gestión de Volúmenes: Los datos de las bases de datos persisten aunque se detengan los contenedores.
