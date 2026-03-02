"""
LaLiga API - Backend REST con FastAPI

API REST para consultar datos de partidos de LaLiga.
Proporciona endpoints para obtener equipos, partidos y estadísticas.

Autor: Alejandro Díaz
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text
import uvicorn

# Configuración de la base de datos SQLite
engine = create_engine(
    'sqlite:///futbol.db', 
    connect_args={"check_same_thread": False}
)

# Inicializar aplicación FastAPI
app = FastAPI(
    title="LaLiga API",
    version="1.0",
    description="API REST para análisis de datos de LaLiga"
)

# Configurar CORS para permitir peticiones desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Endpoints
@app.get("/")
def root():
    return {"message": "⚽ LaLiga API - Bienvenido"}

@app.get("/equipos")
def get_equipos():
    """Devuelve lista de equipos únicos"""
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT DISTINCT team FROM partidos WHERE team IS NOT NULL ORDER BY team"))
            equipos = [row[0] for row in result]
        return {"equipos": equipos}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/partidos/{equipo}")
def get_partidos(equipo: str):
    """Devuelve todos los partidos de un equipo"""
    try:
        with engine.connect() as conn:
            query = text("""
                SELECT date, opponent, venue, result, gf, ga, season 
                FROM partidos 
                WHERE team = :equipo 
                ORDER BY date DESC
            """)
            result = conn.execute(query, {"equipo": equipo})
            partidos = []
            for row in result:
                partidos.append({
                    "fecha": row[0],
                    "rival": row[1],
                    "local": row[2],
                    "resultado": row[3],
                    "goles_favor": row[4] or 0,
                    "goles_contra": row[5] or 0,
                    "temporada": row[6]
                })
        
        if not partidos:
            raise HTTPException(status_code=404, detail="Equipo no encontrado")
        
        return {
            "equipo": equipo,
            "total": len(partidos),
            "partidos": partidos
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/estadisticas/{equipo}")
def get_estadisticas(equipo: str):
    """Devuelve estadísticas de un equipo"""
    try:
        with engine.connect() as conn:
            query = text("""
                SELECT 
                    COUNT(*) as total_partidos,
                    SUM(CASE WHEN gf IS NOT NULL THEN gf ELSE 0 END) as total_goles,
                    SUM(CASE WHEN result = 'W' THEN 1 ELSE 0 END) as victorias
                FROM partidos 
                WHERE team = :equipo
            """)
            result = conn.execute(query, {"equipo": equipo}).fetchone()
        
        if not result or result[0] == 0:
            raise HTTPException(status_code=404, detail="Equipo no encontrado")
        
        total_partidos = result[0]
        total_goles = result[1] or 0
        victorias = result[2] or 0
        
        return {
            "equipo": equipo,
            "total_goles": int(total_goles),
            "total_partidos": total_partidos,
            "victorias": victorias,
            "promedio_goles": round(total_goles / total_partidos, 2) if total_partidos > 0 else 0
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
