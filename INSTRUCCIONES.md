# Guía de Ejecución - ETL Clima

## ⚠️ CONFIGURACIÓN INICIAL IMPORTANTE

### 1. Configurar tu API Key de OpenWeatherMap

Antes de ejecutar el proyecto, **DEBES** configurar tu API Key:

1. Ve a [https://openweathermap.org/api](https://openweathermap.org/api)
2. Crea una cuenta gratuita y obtén tu API Key
3. Abre el archivo `.env` en la raíz del proyecto
4. Reemplaza `tu_api_key_aqui` con tu API Key real:

```env
WEATHER_API_KEY=tu_api_key_real_aqui
```

### 2. Verificar el entorno virtual

El entorno virtual ya está creado. Para activarlo:

```powershell
.\venv\Scripts\Activate.ps1
```

## 📋 TAREAS COMPLETADAS

### ✅ Tarea 1: Guardar datos procesados

Los datos procesados se guardan automáticamente en:
- `data/processed/dim_city.csv`
- `data/processed/fact_weather.csv`

### ✅ Tarea 2: Variables adicionales

Se agregaron al dashboard:
- **Presión atmosférica** (hPa)
- **Velocidad del viento** (m/s)

Estas variables ya están en el modelo y se muestran en el dashboard.

### ✅ Tarea 3: Script Scheduler

Script creado en `scripts/run_loop.py` que ejecuta el pipeline:
- Cada 2 minutos
- Durante 20 minutos
- Total: 10 iteraciones

## 🚀 INSTRUCCIONES DE EJECUCIÓN

### Opción 1: Ejecutar el pipeline una sola vez

```powershell
python -m src.etl.pipeline
```

### Opción 2: Ejecutar el scheduler (10 iteraciones en 20 minutos)

```powershell
python scripts/run_loop.py
```

### Opción 3: Desplegar el dashboard de Streamlit

En una terminal separada (mientras el scheduler está corriendo):

```powershell
streamlit run app/main.py
```

El dashboard se abrirá en tu navegador en `http://localhost:8501`

## 📊 VERIFICACIÓN

### 1. Verificar archivos CSV generados

Después de ejecutar el pipeline, verifica que existan:
```powershell
ls data/processed/
```

Deberías ver:
- `dim_city.csv`
- `fact_weather.csv`

### 2. Verificar la base de datos SQLite

```powershell
ls data/weather.db
```

### 3. Verificar el dashboard

Abre el dashboard con Streamlit y verifica que muestre:
- Temperatura
- Humedad
- **Presión atmosférica** (nueva variable)
- **Velocidad del viento** (nueva variable)
- Gráficas con datos históricos

## 📸 EVIDENCIAS PARA EL REPORTE

### Para cada tarea, captura:

**Tarea 1:**
- Contenido de `data/processed/dim_city.csv`
- Contenido de `data/processed/fact_weather.csv`
- Mensaje de confirmación del pipeline

**Tarea 2:**
- Dashboard mostrando presión atmosférica y velocidad del viento
- Contenido de `fact_weather.csv` mostrando las nuevas columnas
- Query SQL mostrando las columnas en la tabla

**Tarea 3:**
- Output del script `run_loop.py` durante su ejecución
- Dashboard actualizándose con múltiples registros
- Tabla de la base de datos con múltiples timestamps

## 🔧 COMANDOS ÚTILES

### Ver contenido de un CSV
```powershell
Get-Content data/processed/fact_weather.csv | Select-Object -First 10
```

### Consultar la base de datos SQLite (si tienes sqlite3)
```powershell
sqlite3 data/weather.db "SELECT * FROM fact_weather LIMIT 5;"
```

### Ver la estructura de la tabla
```powershell
sqlite3 data/weather.db ".schema fact_weather"
```

## ⚡ EJECUCIÓN RÁPIDA PARA DEMO

1. **Configurar API Key en `.env`** (¡IMPORTANTE!)
2. Abrir 2 terminales en VS Code
3. Terminal 1 (Pipeline):
   ```powershell
   .\venv\Scripts\Activate.ps1
   python scripts/run_loop.py
   ```
4. Terminal 2 (Dashboard):
   ```powershell
   .\venv\Scripts\Activate.ps1
   streamlit run app/main.py
   ```

¡El dashboard se actualizará automáticamente cada vez que el scheduler ejecute el ETL!
