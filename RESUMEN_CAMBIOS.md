# RESUMEN DE CAMBIOS - ETL CLIMA

## 📋 Tareas Completadas

### ✅ Tarea 0: Configuración del Entorno

**Cambios realizados:**
- Creado entorno virtual de Python (`venv/`)
- Instaladas todas las dependencias del `requirements.txt`
- Creado archivo `.env` con configuración de API Key

**Archivos creados/modificados:**
- `.env` - Variables de entorno (API Key)

---

### ✅ Tarea 1: Guardar Datos Procesados [30 pts]

**Objetivo:** Guardar `dim_city_df` y `fact_weather_df` como CSV en `data/processed/`

**Cambios realizados en `src/etl/pipeline.py`:**

```python
# AGREGADO: Import de Path
from pathlib import Path

# AGREGADO: Después de la transformación (línea ~21)
# Guardar DataFrames procesados en data/processed/
processed_path = Path("data/processed")
processed_path.mkdir(parents=True, exist_ok=True)

dim_city_df.to_csv(processed_path / "dim_city.csv", index=False)
fact_weather_df.to_csv(processed_path / "fact_weather.csv", index=False)
print(f"[OK] DataFrames guardados en {processed_path}/")
```

**Archivos afectados:**
- `src/etl/pipeline.py` - Modificado para guardar CSVs

**Resultado:**
- Los archivos CSV se crean/actualizan automáticamente en cada ejecución del ETL
- Ubicación: `data/processed/dim_city.csv` y `data/processed/fact_weather.csv`

**Evidencia para el reporte:**
- Captura del contenido de ambos archivos CSV
- Captura del mensaje de confirmación en la consola

---

### ✅ Tarea 2: Nueva Variable al Modelo [30 pts]

**Objetivo:** Agregar presión atmosférica y velocidad del viento al dashboard

**Cambios realizados:**

**1. Archivo `app/main.py` - Query modificada:**
```python
# MODIFICADO: Query para incluir pressure y wind_speed
query = """
    SELECT
        w.ts_utc,
        c.city_name,
        c.country,
        w.temp,
        w.humidity,
        w.pressure,        -- AGREGADO
        w.wind_speed       -- AGREGADO
    FROM fact_weather w
    JOIN dim_city c ON w.city_id = c.city_id
    ORDER BY w.ts_utc;
"""
```

**2. Archivo `app/main.py` - Dashboard actualizado:**
```python
# MODIFICADO: De 2 columnas a 4 columnas
col1, col2, col3, col4 = st.columns(4)

# AGREGADO: Métricas de presión y viento
col3.metric(
    "Presión atmosférica (hPa)",
    f"{ultimo['pressure']:.0f}" if pd.notnull(ultimo['pressure']) else "N/D",
)
col4.metric(
    "Velocidad del viento (m/s)",
    f"{ultimo['wind_speed']:.1f}" if pd.notnull(ultimo['wind_speed']) else "N/D",
)

# AGREGADO: Nueva gráfica
st.subheader("Presión Atmosférica y Velocidad del Viento")
st.line_chart(
    df_city[["pressure", "wind_speed"]],
    use_container_width=True,
)
```

**Archivos afectados:**
- `app/main.py` - Dashboard actualizado con nuevas variables

**Notas importantes:**
- `src/etl/transform.py` **YA incluía** `pressure` y `wind_speed` en el DataFrame
- `sql/schema.sql` **YA incluía** las columnas en la tabla `fact_weather`
- Solo fue necesario actualizar el dashboard para mostrarlas

**Evidencia para el reporte:**
- Captura del dashboard mostrando las 4 métricas
- Captura de las gráficas con presión y velocidad del viento
- Captura de `fact_weather.csv` mostrando las columnas
- Query SQL mostrando los datos en la BD

---

### ✅ Tarea 3: Script Scheduler [40 pts]

**Objetivo:** Crear script para ejecutar el pipeline cada 2 minutos durante 20 minutos

**Archivo creado: `scripts/run_loop.py`**

```python
def main():
    total_iterations = 10  # 20 minutos / 2 minutos = 10 iteraciones
    interval_seconds = 120  # 2 minutos
    
    for i in range(total_iterations):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] Iteración {i+1}/{total_iterations}: ejecutando ETL...")
        
        try:
            run()  # Ejecuta el pipeline
            print(f"[{timestamp}] ✓ Iteración {i+1} completada exitosamente")
        except Exception as e:
            print(f"[{timestamp}] ✗ Error en iteración {i+1}: {e}")
        
        if i < total_iterations - 1:
            time.sleep(interval_seconds)  # Espera 2 minutos
```

**Características:**
- 10 iteraciones totales (20 minutos / 2 minutos por iteración)
- Intervalo de 120 segundos (2 minutos) entre ejecuciones
- Manejo de errores con try/except
- Timestamps y mensajes informativos
- No espera después de la última iteración

**Archivos creados:**
- `scripts/run_loop.py` - Scheduler principal

**Evidencia para el reporte:**
- Captura del output del scheduler durante su ejecución
- Captura del dashboard actualizándose con múltiples registros
- Captura de la base de datos con múltiples timestamps
- Captura mostrando los 10 registros generados (uno por iteración)

---

## 📁 Archivos Adicionales Creados

### Scripts de Ayuda

**1. `scripts/check_setup.py`**
- Verifica la configuración antes de ejecutar
- Valida API Key, archivos, dependencias
- Útil para debugging

**2. `scripts/test_pipeline.py`**
- Ejecuta el pipeline una sola vez
- Verifica archivos CSV y base de datos
- Muestra estadísticas de los datos

### Documentación

**1. `INSTRUCCIONES.md`**
- Guía completa de uso
- Instrucciones paso a paso
- Comandos útiles
- Checklist para evidencias

**2. Este archivo: `RESUMEN_CAMBIOS.md`**
- Documentación técnica de cambios
- Útil para el reporte

---

## 🚀 Comandos de Ejecución

### Verificar configuración
```powershell
python scripts/check_setup.py
```

### Ejecutar pipeline una vez (prueba)
```powershell
python scripts/test_pipeline.py
```

### Ejecutar pipeline (producción)
```powershell
python -m src.etl.pipeline
```

### Ejecutar scheduler (10 iteraciones en 20 minutos)
```powershell
python scripts/run_loop.py
```

### Ejecutar dashboard
```powershell
streamlit run app/main.py
```

---

## 📊 Estructura de Archivos Modificados/Creados

```
ETL-Clima/
├── .env                          [CREADO] - Variables de entorno
├── INSTRUCCIONES.md              [CREADO] - Guía de uso
├── RESUMEN_CAMBIOS.md            [CREADO] - Este archivo
├── venv/                         [CREADO] - Entorno virtual
├── app/
│   └── main.py                   [MODIFICADO] - Dashboard actualizado
├── scripts/
│   ├── check_setup.py            [CREADO] - Verificar configuración
│   ├── test_pipeline.py          [CREADO] - Prueba rápida
│   └── run_loop.py               [CREADO] - Scheduler (Tarea 3)
└── src/
    └── etl/
        └── pipeline.py           [MODIFICADO] - Guarda CSVs (Tarea 1)
```

---

## ✅ Checklist de Evidencias para el Reporte

### Configuración Inicial
- [ ] Captura del entorno virtual activado
- [ ] Captura de `.env` con API Key (ocultar la key real)
- [ ] Captura del dashboard funcionando

### Tarea 1 (30 pts)
- [ ] Código modificado en `pipeline.py`
- [ ] Contenido de `data/processed/dim_city.csv`
- [ ] Contenido de `data/processed/fact_weather.csv`
- [ ] Mensaje de consola confirmando guardado

### Tarea 2 (30 pts)
- [ ] Código modificado en `app/main.py`
- [ ] Dashboard mostrando 4 métricas (temp, humidity, pressure, wind_speed)
- [ ] Gráficas con presión y velocidad del viento
- [ ] CSV mostrando columnas pressure y wind_speed
- [ ] Query SQL o captura de la tabla fact_weather

### Tarea 3 (40 pts)
- [ ] Código completo de `scripts/run_loop.py`
- [ ] Output del scheduler durante ejecución (mostrar varias iteraciones)
- [ ] Dashboard actualizándose en tiempo real
- [ ] Base de datos con múltiples registros (diferentes timestamps)
- [ ] Captura mostrando 10+ registros en la BD

---

## 🎯 Puntos Clave para el Reporte

1. **Tarea 1:** Los CSVs se guardan automáticamente después de la transformación, antes de cargar a la BD.

2. **Tarea 2:** Las variables `pressure` y `wind_speed` ya existían en el modelo de datos. Solo fue necesario actualizar el dashboard para visualizarlas.

3. **Tarea 3:** El scheduler ejecuta exactamente 10 iteraciones (20 minutos ÷ 2 minutos) con manejo robusto de errores.

4. **Integración:** Todos los componentes funcionan juntos: el scheduler ejecuta el pipeline, que guarda CSVs y actualiza la BD, mientras el dashboard se refresca automáticamente.

---

## 📝 Notas Adicionales

- El proyecto usa Python 3.13.9
- Todas las dependencias están en `requirements.txt`
- La API Key debe obtenerse de OpenWeatherMap (gratuita)
- Los datos se guardan en SQLite (`data/weather.db`)
- El dashboard se actualiza automáticamente (cache de 5 minutos)
