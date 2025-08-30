# SecOps Backend (FastAPI)

Backend base para integraciones de ciberseguridad (Trend Vision One, Qualys).
Incluye configuración por variables de entorno, clientes HTTP con reintentos, rutas básicas y pruebas mínimas.

## Requisitos

- Python 3.10+
- pip

## Instalación

```
cd secops-backend
python -m venv .venv
# En Windows PowerShell
. .venv\Scripts\Activate.ps1
# En cmd.exe
# .venv\Scripts\activate.bat

pip install -r requirements.txt
cp .env.example .env  # O crea .env manualmente
```

Edita `.env` y completa las variables necesarias:

- TVO_BASE_URL, TVO_API_KEY
- QUALYS_BASE_URL, QUALYS_USERNAME, QUALYS_PASSWORD
- REQUEST_TIMEOUT, MAX_RETRIES, LOG_LEVEL

## Ejecutar

```
uvicorn app.main:app --reload
```

Abre: http://127.0.0.1:8000/health

## Endpoints

- GET `/health` – estado del servicio.
- GET `/integrations/trend/alerts?limit=10` – ejemplo de consulta de alertas (requiere credenciales).
- GET `/integrations/qualys/hosts?limit=10` – ejemplo de consulta de hosts (requiere credenciales).

## Estructura

```
secops-backend/
├─ app/
│  ├─ core/            # Configuración, logging, HTTP helpers
│  ├─ integrations/    # Clientes de integraciones (Trend, Qualys)
│  └─ api/routes/      # Rutas FastAPI
└─ tests/              # Pruebas básicas
```

## Notas de Seguridad

- Las credenciales se cargan desde variables de entorno (archivo `.env` opcional para desarrollo). No las subas a git.
- Se aplican timeouts y reintentos exponenciales para robustez de red.

## Próximos pasos sugeridos

- Añadir autenticación (API key o OAuth) para proteger los endpoints.
- Añadir más endpoints específicos de Trend/Qualys y normalización de datos.
- Añadir caching y colas (RQ/Celery) si hay tareas pesadas.
