"""
Script para ejecutar el pipeline ETL cada 2 minutos durante 20 minutos.
Total: 10 iteraciones (20 minutos / 2 minutos por iteración)
"""
import time
from datetime import datetime
from src.etl.pipeline import run


def main():
    """
    Ejecuta el pipeline ETL cada 2 minutos durante 20 minutos.
    Total de iteraciones: 10
    """
    total_iterations = 10  # 20 minutos / 2 minutos = 10 iteraciones
    interval_seconds = 120  # 2 minutos
    
    print("="*60)
    print("INICIANDO SCHEDULER DEL PIPELINE ETL")
    print(f"Total de iteraciones: {total_iterations}")
    print(f"Intervalo entre ejecuciones: {interval_seconds} segundos ({interval_seconds/60:.0f} minutos)")
    print(f"Tiempo total estimado: {total_iterations * interval_seconds / 60:.0f} minutos")
    print("="*60)
    print()
    
    for i in range(total_iterations):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n{'='*60}")
        print(f"[{timestamp}] Iteración {i+1}/{total_iterations}: ejecutando ETL...")
        print(f"{'='*60}")
        
        try:
            run()
            print(f"[{timestamp}] ✓ Iteración {i+1} completada exitosamente")
        except Exception as e:
            print(f"[{timestamp}] ✗ Error en iteración {i+1}: {e}")
        
        # No esperar después de la última iteración
        if i < total_iterations - 1:
            print(f"\n⏳ Esperando {interval_seconds} segundos hasta la próxima ejecución...")
            time.sleep(interval_seconds)
    
    print("\n" + "="*60)
    print("SCHEDULER FINALIZADO")
    print(f"Total de iteraciones completadas: {total_iterations}")
    print("="*60)


if __name__ == "__main__":
    main()
