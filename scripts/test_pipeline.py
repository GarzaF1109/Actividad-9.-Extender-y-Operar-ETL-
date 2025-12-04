"""
Script de prueba rápida para verificar el pipeline ETL
Ejecuta el pipeline una sola vez y muestra los resultados
"""
import sys
from pathlib import Path

# Agregar el directorio raíz al path
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.etl.pipeline import run
import pandas as pd


def verificar_archivos():
    """Verifica que los archivos CSV se hayan creado correctamente"""
    processed_path = Path("data/processed")
    
    print("\n" + "="*60)
    print("VERIFICANDO ARCHIVOS GENERADOS")
    print("="*60)
    
    # Verificar dim_city.csv
    dim_city_path = processed_path / "dim_city.csv"
    if dim_city_path.exists():
        print(f"✓ {dim_city_path} existe")
        df_city = pd.read_csv(dim_city_path)
        print(f"  - Filas: {len(df_city)}")
        print(f"  - Columnas: {list(df_city.columns)}")
        print("\nPrimeras filas de dim_city.csv:")
        print(df_city.head())
    else:
        print(f"✗ {dim_city_path} NO existe")
    
    print("\n" + "-"*60 + "\n")
    
    # Verificar fact_weather.csv
    fact_weather_path = processed_path / "fact_weather.csv"
    if fact_weather_path.exists():
        print(f"✓ {fact_weather_path} existe")
        df_weather = pd.read_csv(fact_weather_path)
        print(f"  - Filas: {len(df_weather)}")
        print(f"  - Columnas: {list(df_weather.columns)}")
        print("\nPrimeras filas de fact_weather.csv:")
        print(df_weather.head())
        
        # Verificar que las nuevas columnas existen
        print("\n" + "-"*60)
        print("VERIFICANDO NUEVAS VARIABLES:")
        if 'pressure' in df_weather.columns:
            print(f"✓ Columna 'pressure' presente")
            print(f"  - Valores: {df_weather['pressure'].describe()}")
        else:
            print(f"✗ Columna 'pressure' NO presente")
            
        if 'wind_speed' in df_weather.columns:
            print(f"✓ Columna 'wind_speed' presente")
            print(f"  - Valores: {df_weather['wind_speed'].describe()}")
        else:
            print(f"✗ Columna 'wind_speed' NO presente")
    else:
        print(f"✗ {fact_weather_path} NO existe")
    
    print("\n" + "="*60)


def verificar_base_datos():
    """Verifica que los datos se hayan cargado en SQLite"""
    from src.utils.db import get_engine
    
    print("\n" + "="*60)
    print("VERIFICANDO BASE DE DATOS SQLite")
    print("="*60)
    
    try:
        engine = get_engine()
        
        # Verificar dim_city
        query_city = "SELECT COUNT(*) as total FROM dim_city"
        df_city_count = pd.read_sql(query_city, engine)
        print(f"✓ Tabla dim_city: {df_city_count['total'].iloc[0]} registros")
        
        # Verificar fact_weather
        query_weather = "SELECT COUNT(*) as total FROM fact_weather"
        df_weather_count = pd.read_sql(query_weather, engine)
        print(f"✓ Tabla fact_weather: {df_weather_count['total'].iloc[0]} registros")
        
        # Mostrar últimos registros
        query_last = """
            SELECT 
                c.city_name,
                w.ts_utc,
                w.temp,
                w.humidity,
                w.pressure,
                w.wind_speed
            FROM fact_weather w
            JOIN dim_city c ON w.city_id = c.city_id
            ORDER BY w.ts_utc DESC
            LIMIT 5
        """
        df_last = pd.read_sql(query_last, engine)
        print("\nÚltimos 5 registros:")
        print(df_last)
        
    except Exception as e:
        print(f"✗ Error al consultar la base de datos: {e}")
    
    print("="*60)


def main():
    """Ejecuta el pipeline y verifica los resultados"""
    print("\n" + "="*60)
    print("PRUEBA RÁPIDA DEL PIPELINE ETL")
    print("="*60)
    print()
    
    print("Ejecutando pipeline ETL...")
    try:
        run()
        print("\n✓ Pipeline ejecutado exitosamente")
    except Exception as e:
        print(f"\n✗ Error al ejecutar el pipeline: {e}")
        return
    
    # Verificar archivos CSV
    verificar_archivos()
    
    # Verificar base de datos
    verificar_base_datos()
    
    print("\n" + "="*60)
    print("PRUEBA COMPLETADA")
    print("="*60)
    print("\nSiguientes pasos:")
    print("1. Revisa los archivos en data/processed/")
    print("2. Ejecuta el dashboard: streamlit run app/main.py")
    print("3. Para prueba completa: python scripts/run_loop.py")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
