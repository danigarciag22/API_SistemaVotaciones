# Sistema de Votaciones API

Esta es una API RESTful desarrollada con FastAPI, PostgreSQL y SQLAlchemy para gestionar un sistema de votaciones.

## Requisitos
- Python 3.14+
- PostgreSQL

## Configuración y Ejecución

1. **Crear y activar un entorno virtual** (opcional pero recomendado):
```bash
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# venv\Scripts\activate   # En Windows
```

2. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

3. **Iniciar Docker**:
Para levantar los servicios definidos en `docker-compose.yml`, ejecuta el siguiente comando en la raíz del proyecto:

```bash
docker-compose up
```

Esto iniciará todos los contenedores necesarios para el sistema.

4. **Configurar variables de entorno**:
Es necesario tener un servidor de PostgreSQL corriendo. Configura la URL de conexión exportando la variable `DATABASE_URL`.
```bash
export DATABASE_URL="postgresql://usuario:password@localhost:5432/votaciones"
```

4. **Ejecutar la aplicación**:
Inicia el servidor usando uvicorn:
```bash
uvicorn main:app --reload
```
La aplicación estará corriendo en `http://localhost:8000`.

## Documentación API Automática (Swagger UI)

Una vez que la aplicación esté corriendo, visita `http://localhost:8000/docs` para ver e interactuar con la documentación automática de los endpoints mediante la interfaz de Swagger.

## Endpoints y Ejemplos con `curl`

### Votantes

- **Registrar Votante (`POST /voters/`)**
```bash
curl -X POST "http://localhost:8000/voters/" \
     -H "Content-Type: application/json" \
     -d '{"name": "Juan Perez", "email": "juan@example.com"}'
```

- **Obtener Votantes (`GET /voters/`)**
```bash
curl -X GET "http://localhost:8000/voters/"
```

- **Obtener Votante por ID (`GET /voters/{id}`)**
```bash
curl -X GET "http://localhost:8000/voters/1"
```

- **Eliminar Votante (`DELETE /voters/{id}`)**
```bash
curl -X DELETE "http://localhost:8000/voters/1"
```

### Candidatos

- **Registrar Candidato (`POST /candidates/`)**
```bash
curl -X POST "http://localhost:8000/candidates/" \
     -H "Content-Type: application/json" \
     -d '{"name": "Ana Gomez", "email": "ana@candidata.com", "party": "Partido Verde"}'
```

- **Obtener Candidatos (`GET /candidates/`)**
```bash
curl -X GET "http://localhost:8000/candidates/"
```

- **Obtener Candidato por ID (`GET /candidates/{id}`)**
```bash
curl -X GET "http://localhost:8000/candidates/1"
```

- **Eliminar Candidato (`DELETE /candidates/{id}`)**
```bash
curl -X DELETE "http://localhost:8000/candidates/1"
```

### Votos

- **Registrar Voto (`POST /votes/`)**
```bash
curl -X POST "http://localhost:8000/votes/" \
     -H "Content-Type: application/json" \
     -d '{"voter_id": 1, "candidate_id": 1}'
```

- **Obtener Todos los Votos Registrados (`GET /votes/`)**
```bash
curl -X GET "http://localhost:8000/votes/"
```

- **Obtener Estadísticas (`GET /votes/statistics`)**
```bash
curl -X GET "http://localhost:8000/votes/statistics"
```
La respuesta de este endpoint incluye la cantidad de personas que han votado y los votos con porcentaje para cada candidato.

## Manejo de Reglas de Negocio


## Iniciar Docker

Para levantar los servicios definidos en `docker-compose.yml`, ejecuta el siguiente comando en la raíz del proyecto:

```bash
docker-compose up
```

Esto iniciará todos los contenedores necesarios para el sistema.
