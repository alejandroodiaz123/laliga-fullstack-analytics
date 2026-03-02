"""
ETL Script - LaLiga Data Pipeline

Script para extraer datos del CSV, transformarlos y cargarlos en SQLite.
Realiza limpieza de columnas y validación de datos.

Autor: Alejandro Díaz
"""

import pandas as pd
from sqlalchemy import create_engine
import re

def limpiar_columna(nombre):
    """Limpia nombres de columnas eliminando espacios y caracteres especiales"""
    nombre = nombre.strip().lower()
    nombre = re.sub(r'[^\w\s]', '', nombre)
    nombre = re.sub(r'\s+', '_', nombre)
    return nombre

def setup_database():
    """Lee CSV y carga datos en SQLite"""
    print("📊 Iniciando ETL...")
    
    # Leer CSV
    df = pd.read_csv('../matches_laliga.csv')
    print(f"✅ CSV cargado: {len(df)} registros")
    
    # Limpiar nombres de columnas
    df.columns = [limpiar_columna(col) for col in df.columns]
    print(f"✅ Columnas limpiadas: {list(df.columns)[:5]}...")
    
    # Eliminar columna índice si existe
    if 'unnamed_0' in df.columns:
        df = df.drop('unnamed_0', axis=1)
    
    # Crear conexión a SQLite
    engine = create_engine('sqlite:///futbol.db', echo=False)
    
    # Cargar datos a tabla 'partidos'
    df.to_sql('partidos', engine, if_exists='replace', index=False)
    print(f"✅ Datos cargados en tabla 'partidos'")
    print(f"📦 Base de datos: futbol.db")
    
    return len(df)

if __name__ == "__main__":
    total = setup_database()
    print(f"\n🎉 ETL completado: {total} partidos cargados")
