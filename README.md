# ⚽ LaLiga Full Stack Analytics

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Proyecto Full Stack profesional que consume datos de LaLiga desde un CSV, los sirve mediante una API REST segura y los visualiza en un frontend interactivo.

## 🎯 Características Principales

- ✅ **API REST segura** con FastAPI y validación de datos
- ✅ **ETL automatizado** con Pandas y SQLAlchemy
- ✅ **Frontend moderno** sin frameworks (Vanilla JS + Pico.css)
- ✅ **Código seguro** sin vulnerabilidades de inyección
- ✅ **Responsive design** compatible con móviles
- ✅ **Documentación automática** con Swagger UI

## 🏗️ Arquitectura

```
fullstack-laliga/
├── backend/
│   ├── setup_db.py      # ETL: CSV → SQLite
│   ├── main.py          # API FastAPI
│   ├── requirements.txt
│   └── futbol.db        # (generado)
├── frontend/
│   ├── index.html       # UI con Pico.css
│   └── app.js           # Lógica fetch API
└── README.md
```

## 🛠️ Stack Tecnológico

**Backend:**
- Python 3.9+
- FastAPI (API REST moderna y rápida)
- SQLAlchemy (ORM)
- SQLite (Base de datos)
- Pandas (ETL y análisis de datos)
- Uvicorn (Servidor ASGI)

**Frontend:**
- HTML5 semántico
- Pico.css (Framework CSS minimalista)
- Vanilla JavaScript (ES6+)
- Fetch API para consumo REST

**Seguridad:**
- Sanitización de inputs
- Protección contra XSS
- CORS configurado
- Dependencias actualizadas sin vulnerabilidades

## 🚀 Instalación y Ejecución

### Requisitos Previos
- Python 3.9 o superior
- pip (gestor de paquetes de Python)

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/laliga-fullstack.git
cd laliga-fullstack/fullstack-laliga
```

### 2️⃣ Instalar dependencias

```bash
cd backend
python -m pip install -r requirements.txt
```

### 3️⃣ Ejecutar ETL (cargar datos)

```bash
python setup_db.py
```

Esto creará `futbol.db` con todos los datos del CSV.

### 4️⃣ Iniciar API Backend

```bash
python main.py
```

La API estará disponible en: `http://localhost:8000`

📚 **Documentación interactiva**: `http://localhost:8000/docs`

### 5️⃣ Abrir Frontend

Abre `frontend/index.html` en tu navegador o usa un servidor local:

```bash
cd ../frontend
python -m http.server 3000
```

Luego abre: `http://localhost:3000`

## 📡 Endpoints API

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/equipos` | Lista de equipos únicos |
| GET | `/partidos/{equipo}` | Partidos de un equipo |
| GET | `/estadisticas/{equipo}` | Estadísticas del equipo |

## 🎯 Funcionalidades

### Backend
- ✅ ETL automatizado con limpieza de columnas
- ✅ API REST con FastAPI y CORS habilitado
- ✅ Base de datos SQLite con SQLAlchemy ORM
- ✅ Manejo robusto de errores con HTTPException
- ✅ Queries SQL parametrizadas (protección contra SQL injection)
- ✅ Validación de datos con Pydantic

### Frontend
- ✅ Interfaz responsive con Pico.css
- ✅ Búsqueda interactiva de equipos
- ✅ Visualización de estadísticas en tiempo real
- ✅ Tarjetas de partidos con resultados coloreados
- ✅ Sistema de notificaciones personalizado
- ✅ Sanitización de HTML (protección contra XSS)
- ✅ Loading states para mejor UX

## 📊 Estructura de Datos

El proyecto espera un CSV (`matches_laliga.csv`) con las siguientes columnas:

| Columna | Tipo | Descripción |
|---------|------|-------------|
| `date` | string | Fecha del partido (YYYY-MM-DD) |
| `team` | string | Nombre del equipo |
| `opponent` | string | Equipo rival |
| `venue` | string | Home/Away |
| `result` | string | W/D/L (Victoria/Empate/Derrota) |
| `gf` | int | Goles a favor |
| `ga` | int | Goles en contra |
| `xg` | float | Expected Goals |
| `xga` | float | Expected Goals Against |
| `season` | int | Temporada |

## 🔒 Seguridad

Este proyecto implementa las siguientes medidas de seguridad:

- **Protección XSS**: Sanitización de HTML en el frontend
- **SQL Injection**: Queries parametrizadas con SQLAlchemy
- **CORS**: Configurado correctamente para desarrollo
- **Dependencias**: Actualizadas sin vulnerabilidades conocidas
- **Validación**: Inputs validados en backend con Pydantic

## 🧪 Testing

Para probar la API manualmente:

```bash
# Obtener lista de equipos
curl http://localhost:8000/equipos

# Obtener partidos de un equipo
curl http://localhost:8000/partidos/Barcelona

# Obtener estadísticas
curl http://localhost:8000/estadisticas/Barcelona
```

## 📈 Mejoras Futuras

- [ ] Tests unitarios con pytest
- [ ] Autenticación JWT
- [ ] Paginación en endpoints
- [ ] Filtros avanzados (por temporada, fecha)
- [ ] Gráficos con Chart.js
- [ ] Deploy en AWS/Heroku
- [ ] Docker containerization
- [ ] CI/CD con GitHub Actions

## 👨‍💻 Autor

**Alejandro Díaz**

Proyecto de portfolio para demostrar habilidades en:
- 🐍 Python (FastAPI, Pandas, SQLAlchemy)
- 🌐 Desarrollo Full Stack
- 📊 Ingeniería de Datos (ETL)
- 🔒 Seguridad en aplicaciones web
- 🎨 Frontend moderno sin frameworks
- 📚 Documentación técnica

## 📝 Licencia

MIT License - Siéntete libre de usar este proyecto para aprender o como base para tus propios proyectos.

---

⭐ Si te gustó este proyecto, dale una estrella en GitHub!
