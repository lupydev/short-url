# Short URL - Acortador de URLs

Un servicio simple y rápido para acortar URLs construido con FastAPI y SQLModel.

## 🚀 Características

- ✅ Acortar URLs largas a códigos de 8 caracteres
- ✅ Redirección automática a la URL original
- ✅ API REST con documentación automática
- ✅ Base de datos SQLite integrada
- ✅ Validación de URLs

## 📋 Requisitos

- Python 3.13+
- UV (gestor de paquetes)

## 🛠️ Instalación

1. Clona el repositorio:

```bash
git clone <url-del-repo>
cd short-url
```

2. Las dependencias se instalan automáticamente con `uv`:

```bash
uv sync
```

## 🏃‍♂️ Uso

### Ejecutar el servidor

```bash
uv run uvicorn app.main:app --reload --port 8001
```

El servidor estará disponible en: `http://127.0.0.1:8001`

### Documentación API

Visita `http://127.0.0.1:8001/docs` para ver la documentación interactiva de la API.

## 📡 Endpoints

### Acortar una URL

```http
POST /url/shorten/
Content-Type: application/json

{
  "original_url": "https://ejemplo.com/url-muy-larga"
}
```

**Respuesta:**

```json
{
  "short_url": "abc123XY",
  "original_url": "https://ejemplo.com/url-muy-larga"
}
```

### Redireccionar a URL original

```http
GET /url/{short_url}
```

Redirige automáticamente a la URL original.

### Obtener información de URL (Debug)

```http
GET /url/info/{short_url}
```

Muestra información de la URL sin redireccionar.

## 🗂️ Estructura del Proyecto

```
app/
├── main.py              # Aplicación FastAPI principal
├── api/
│   ├── main.py          # Router principal de la API
│   └── router/
│       └── short_url.py # Endpoints de URLs
├── core/
│   └── db.py           # Configuración de base de datos
├── model/
│   └── url.py          # Modelos SQLModel
└── utils/
    └── short_url.py    # Utilidades para crear URLs
```

## 🧪 Ejemplo de Uso

1. **Acortar una URL:**

```bash
curl -X POST "http://127.0.0.1:8001/url/shorten/" \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://www.google.com"}'
```

2. **Usar la URL acortada:**

```bash
curl -L "http://127.0.0.1:8001/url/abc123XY"
```

## 📝 Notas

- Las URLs se almacenan en una base de datos SQLite local (`short_url.db`)
- Los códigos cortos se generan automáticamente con 8 caracteres aleatorios
