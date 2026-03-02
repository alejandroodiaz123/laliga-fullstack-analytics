import pandas as pd
import numpy as np

def limpiar_datos(ruta_csv):
    """
    Limpia el dataset de LaLiga
    """
    # Leer CSV
    df = pd.read_csv(ruta_csv)
    
    # 1. Eliminar columna índice sin nombre
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)
    
    # 2. Convertir fecha a datetime
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    
    # 3. Limpiar valores nulos en columnas numéricas clave
    columnas_numericas = ['gf', 'ga', 'xg', 'xga', 'poss', 'attendance', 'sh', 'sot', 'dist']
    for col in columnas_numericas:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            df[col] = df[col].fillna(0)
    
    # 4. Limpiar columnas categóricas
    df['venue'] = df['venue'].fillna('Unknown')
    df['result'] = df['result'].fillna('Unknown')
    df['team'] = df['team'].fillna('Unknown')
    df['opponent'] = df['opponent'].fillna('Unknown')
    
    # 5. Crear columnas derivadas útiles
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['goal_diff'] = df['gf'] - df['ga']
    df['xg_diff'] = df['xg'] - df['xga']
    df['eficiencia_gol'] = np.where(df['xg'] > 0, df['gf'] / df['xg'], 0)
    
    # 6. Eliminar duplicados
    df = df.drop_duplicates()
    
    # 7. Filtrar filas con datos mínimos válidos
    df = df[df['team'] != 'Unknown']
    df = df[df['date'].notna()]
    
    return df

if __name__ == "__main__":
    # Limpiar datos
    df_limpio = limpiar_datos('matches_laliga.csv')
    
    # Guardar dataset limpio
    df_limpio.to_csv('matches_laliga_clean.csv', index=False)
    
    print(f"✅ Datos limpiados: {len(df_limpio)} registros")
    print(f"📊 Columnas: {list(df_limpio.columns)}")
    print(f"\n🔍 Valores nulos por columna:")
    print(df_limpio.isnull().sum()[df_limpio.isnull().sum() > 0])
