# Task API - FastAPI Production

Una API RESTful moderna construida con **FastAPI** y **SQLAlchemy** para gestionar categorías de tareas.

## 📋 Descripción

Esta aplicación implementa una API de producción que demuestra:
- Arquitectura modular con routers, servicios y modelos
- Base de datos SQLite con SQLAlchemy ORM
- Validación con Pydantic
- Logging estructurado
- Endpoints de healthcheck
- Documentación interactiva con Swagger

## 🚀 Requisitos previos

- Python 3.10+
- pip (gestor de paquetes)
- Git

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/IvanJara95/curso-api-python.git
cd task_api
```

### 2. Crear entorno virtual

```bash
# En macOS/Linux
python3 -m venv venv
source venv/bin/activate

# En Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r app/requirements.txt
```

## ⚙️ Configuración

Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:

```env
DATABASE_URL=sqlite:///./test.db
APP_NAME=FastAPI_Production
LOG_LEVEL=INFO
```

## 🏃 Ejecutar el servidor

```bash
uvicorn app.main:app --reload
```

El servidor estará disponible en: **http://localhost:8000**

### Documentación interactiva

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📚 Endpoints principales

### Categories

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/category/` | Obtener todas las categorías |
| `POST` | `/category/` | Crear nueva categoría |
| `GET` | `/category/idCategory?id={id}` | Obtener categoría por ID |
| `PUT` | `/category/updateCategory` | Actualizar categoría |

### Health Check

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/` | Root endpoint - Bienvenida |

### Ejemplos de uso

#### Obtener todas las categorías
```bash
curl http://localhost:8000/category/
```

#### Crear una categoría
```bash
curl -X POST "http://localhost:8000/category/?name=Trabajo&description=Tareas%20del%20trabajo" \
  -H "Content-Type: application/json"
```

#### Obtener categoría por ID
```bash
curl http://localhost:8000/category/idCategory?id=1
```

#### Actualizar categoría
```bash
curl -X PUT "http://localhost:8000/category/updateCategory?id=1&name=Trabajo&description=Nuevas%20tareas"
```

## 🗂️ Estructura del proyecto

```
task_api/
├── app/
│   ├── main.py                 # Aplicación principal FastAPI
│   ├── requirements.txt         # Dependencias del proyecto
│   ├── core/
│   │   ├── config.py           # Configuración de la app
│   │   ├── database.py         # Conexión a SQLite
│   │   ├── logger.py           # Logging estructurado
│   │   └── __init__.py
│   ├── models/
│   │   ├── category_model.py   # Modelo SQLAlchemy de Category
│   │   └── __init__.py
│   ├── services/
│   │   ├── category_service.py # Lógica de negocio
│   │   └── __init__.py
│   ├── routers/
│   │   ├── category_router.py  # Endpoints de Category
│   │   └── __init__.py
│   ├── test/
│   │   ├── test_category.py    # Tests unitarios
│   │   └── __init__.py
│   └── __pycache__/
├── README.md                    # Este archivo
└── .env                         # Variables de entorno
```

## 🧪 Tests

Ejecutar los tests con pytest:

```bash
pytest app/test/ -v
```

## 🔧 Tecnologías utilizadas

- **FastAPI** - Framework web asincrónico
- **SQLAlchemy** - ORM para base de datos
- **Pydantic** - Validación de datos
- **SQLite** - Base de datos
- **Pytest** - Testing
- **Uvicorn** - Servidor ASGI

## 📝 Logs

Los logs se registran en `app.log` con el siguiente formato:

```
2025-11-18 10:30:45 - INFO - Retrieved all categories [...]
2025-11-18 10:31:20 - INFO - Category created: Trabajo
```

## 👨‍💻 Autor

**Iván Jara** - [@IvanJara95](https://github.com/IvanJara95)

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Para cambios importantes, abre un issue primero para discutir los cambios propuestos.

---

**Última actualización:** Noviembre 18, 2025
