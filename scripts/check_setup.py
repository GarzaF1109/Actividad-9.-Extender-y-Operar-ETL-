"""
Script para verificar que todo esté configurado correctamente
antes de ejecutar el pipeline ETL
"""
import os
import sys
from pathlib import Path

# Agregar el directorio raíz al path
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


def verificar_archivos_config():
    """Verifica que existan los archivos de configuración necesarios"""
    print("\n" + "="*60)
    print("1. VERIFICANDO ARCHIVOS DE CONFIGURACIÓN")
    print("="*60)
    
    archivos_requeridos = [
        (".env", "Archivo de variables de entorno"),
        ("config/cities.csv", "Lista de ciudades"),
        ("config/settings.yaml", "Configuración del ETL"),
    ]
    
    todos_ok = True
    for archivo, descripcion in archivos_requeridos:
        ruta = ROOT_DIR / archivo
        if ruta.exists():
            print(f"✓ {archivo:30} - {descripcion}")
        else:
            print(f"✗ {archivo:30} - {descripcion} [FALTA]")
            todos_ok = False
    
    return todos_ok


def verificar_api_key():
    """Verifica que la API Key esté configurada"""
    print("\n" + "="*60)
    print("2. VERIFICANDO API KEY")
    print("="*60)
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("WEATHER_API_KEY")
    
    if not api_key:
        print("✗ WEATHER_API_KEY no está definida en .env")
        print("\n⚠️  ACCIÓN REQUERIDA:")
        print("   1. Abre el archivo .env")
        print("   2. Reemplaza 'tu_api_key_aqui' con tu API Key real")
        print("   3. Obtén tu API Key en: https://openweathermap.org/api")
        return False
    elif api_key == "tu_api_key_aqui":
        print("✗ WEATHER_API_KEY tiene el valor por defecto")
        print("\n⚠️  ACCIÓN REQUERIDA:")
        print("   1. Abre el archivo .env")
        print("   2. Reemplaza 'tu_api_key_aqui' con tu API Key real")
        print("   3. Obtén tu API Key en: https://openweathermap.org/api")
        return False
    else:
        print(f"✓ WEATHER_API_KEY está configurada")
        print(f"  Longitud: {len(api_key)} caracteres")
        print(f"  Primeros 8 caracteres: {api_key[:8]}...")
        return True


def verificar_ciudades():
    """Verifica que haya ciudades configuradas"""
    print("\n" + "="*60)
    print("3. VERIFICANDO CIUDADES")
    print("="*60)
    
    try:
        import pandas as pd
        cities_path = ROOT_DIR / "config" / "cities.csv"
        df = pd.read_csv(cities_path)
        
        print(f"✓ Archivo cities.csv leído correctamente")
        print(f"  Total de ciudades: {len(df)}")
        print(f"  Columnas: {list(df.columns)}")
        print("\nCiudades configuradas:")
        for _, row in df.iterrows():
            print(f"  - {row['city_name']}, {row['country']} ({row['lat']}, {row['lon']})")
        
        return True
    except Exception as e:
        print(f"✗ Error al leer cities.csv: {e}")
        return False


def verificar_dependencias():
    """Verifica que las dependencias estén instaladas"""
    print("\n" + "="*60)
    print("4. VERIFICANDO DEPENDENCIAS")
    print("="*60)
    
    dependencias = [
        ("pandas", "Procesamiento de datos"),
        ("requests", "Llamadas HTTP a la API"),
        ("sqlalchemy", "Base de datos SQLite"),
        ("streamlit", "Dashboard web"),
        ("yaml", "Configuración YAML"),
        ("dotenv", "Variables de entorno"),
    ]
    
    todas_ok = True
    for modulo, descripcion in dependencias:
        try:
            if modulo == "yaml":
                __import__("yaml")
            elif modulo == "dotenv":
                __import__("dotenv")
            else:
                __import__(modulo)
            print(f"✓ {modulo:15} - {descripcion}")
        except ImportError:
            print(f"✗ {modulo:15} - {descripcion} [NO INSTALADO]")
            todas_ok = False
    
    if not todas_ok:
        print("\n⚠️  ACCIÓN REQUERIDA:")
        print("   Instala las dependencias con:")
        print("   pip install -r requirements.txt")
    
    return todas_ok


def verificar_directorios():
    """Verifica y crea los directorios necesarios"""
    print("\n" + "="*60)
    print("5. VERIFICANDO DIRECTORIOS")
    print("="*60)
    
    directorios = [
        "data",
        "data/raw",
        "data/processed",
    ]
    
    for directorio in directorios:
        ruta = ROOT_DIR / directorio
        if ruta.exists():
            print(f"✓ {directorio:20} existe")
        else:
            print(f"⚠ {directorio:20} no existe, creando...")
            ruta.mkdir(parents=True, exist_ok=True)
            print(f"✓ {directorio:20} creado")
    
    return True


def main():
    """Ejecuta todas las verificaciones"""
    print("\n" + "="*60)
    print("VERIFICACIÓN DE CONFIGURACIÓN - ETL CLIMA")
    print("="*60)
    
    resultados = []
    
    # Ejecutar todas las verificaciones
    resultados.append(("Archivos de configuración", verificar_archivos_config()))
    resultados.append(("API Key", verificar_api_key()))
    resultados.append(("Ciudades", verificar_ciudades()))
    resultados.append(("Dependencias", verificar_dependencias()))
    resultados.append(("Directorios", verificar_directorios()))
    
    # Resumen final
    print("\n" + "="*60)
    print("RESUMEN DE VERIFICACIÓN")
    print("="*60)
    
    todas_ok = True
    for nombre, resultado in resultados:
        estado = "✓ OK" if resultado else "✗ ERROR"
        print(f"{estado:10} {nombre}")
        if not resultado:
            todas_ok = False
    
    print("="*60)
    
    if todas_ok:
        print("\n✅ ¡Todo está configurado correctamente!")
        print("\nPuedes ejecutar:")
        print("  - Prueba rápida: python scripts/test_pipeline.py")
        print("  - Pipeline completo: python -m src.etl.pipeline")
        print("  - Scheduler: python scripts/run_loop.py")
        print("  - Dashboard: streamlit run app/main.py")
    else:
        print("\n❌ Hay problemas de configuración")
        print("\nRevisa los errores arriba y corrígelos antes de continuar.")
        print("\nConsulta INSTRUCCIONES.md para más detalles.")
    
    print("\n" + "="*60 + "\n")
    
    return 0 if todas_ok else 1


if __name__ == "__main__":
    sys.exit(main())
