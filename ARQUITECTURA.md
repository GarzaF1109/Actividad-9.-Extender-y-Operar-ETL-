# 📊 Arquitectura del Proyecto ETL-Clima

## 🏗️ Diagrama de Flujo del ETL

```
┌─────────────────────────────────────────────────────────────────┐
│                     SCRIPT SCHEDULER                             │
│                   (scripts/run_loop.py)                          │
│                                                                  │
│  Ejecuta cada 2 minutos durante 20 minutos (10 iteraciones)    │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ETL PIPELINE                                  │
│                 (src/etl/pipeline.py)                           │
└────────┬────────────────┬─────────────────┬─────────────────────┘
         │                │                 │
    1. EXTRACT       2. TRANSFORM       3. LOAD
         │                │                 │
         ▼                ▼                 ▼
┌────────────────┐ ┌────────────────┐ ┌──────────────────┐
│  OpenWeather   │ │  Procesar      │ │   Guardar en:    │
│      API       │ │   Datos        │ │                  │
│                │ │                │ │  • SQLite DB     │
│  4 Ciudades:   │ │ DataFrames:    │ │  • CSVs          │
│  • Mérida      │ │ • dim_city_df  │ │                  │
│  • Mexico City │ │ • fact_weather │ │ data/processed/  │
│  • Monterrey   │ │                │ │ • dim_city.csv   │
│  • Guadalajara │ │                │ │ • fact_weather   │
└────────────────┘ └────────────────┘ └──────────────────┘
         │                                      │
         ▼                                      ▼
┌────────────────┐                    ┌──────────────────┐
│  data/raw/     │                    │  data/weather.db │
│  JSON files    │                    │                  │
│  (opcional)    │                    │  Tablas:         │
└────────────────┘                    │  • dim_city      │
                                      │  • fact_weather  │
                                      └────────┬─────────┘
                                               │
                                               ▼
                                      ┌──────────────────┐
                                      │   DASHBOARD      │
                                      │  (app/main.py)   │
                                      │                  │
                                      │  Streamlit Web   │
                                      │  localhost:8501  │
                                      └──────────────────┘
```

## 📦 Estructura de Datos

### Tabla: dim_city (Dimensión)
```
┌─────────┬───────────┬─────────┬──────┬───────┐
│city_id  │city_name  │ country │ lat  │  lon  │
├─────────┼───────────┼─────────┼──────┼───────┤
│    1    │  Merida   │   mx    │20.97 │-89.62 │
│    2    │Mexico City│   mx    │19.43 │-99.13 │
│    3    │ Monterrey │   mx    │25.67 │-100.31│
│    4    │Guadalajara│   mx    │20.67 │-103.35│
└─────────┴───────────┴─────────┴──────┴───────┘
```

### Tabla: fact_weather (Hechos)
```
┌───────────┬─────────┬─────────────────┬──────┬──────────┬──────────┬────────────┐
│weather_id │city_id  │     ts_utc      │ temp │ humidity │ pressure │ wind_speed │
├───────────┼─────────┼─────────────────┼──────┼──────────┼──────────┼────────────┤
│     1     │    1    │2025-12-03 10:00 │ 25.3 │    65    │   1013   │    3.5     │
│     2     │    2    │2025-12-03 10:00 │ 18.7 │    45    │   1020   │    2.1     │
│    ...    │   ...   │      ...        │ ...  │   ...    │   ...    │    ...     │
└───────────┴─────────┴─────────────────┴──────┴──────────┴──────────┴────────────┘

Columnas adicionales:
• feels_like      (Sensación térmica)
• wind_deg        (Dirección del viento)
• clouds          (Nubosidad %)
• uvi             (Índice UV - puede ser NULL)
• weather_main    (Descripción corta: "Clear", "Clouds", etc.)
• weather_description (Descripción larga: "cielo claro", etc.)
• created_at      (Timestamp de inserción)
```

## 🔄 Flujo de Ejecución del Scheduler

```
Iteración 1 (t=0min)
    ↓ [Ejecutar pipeline]
    ↓ [Guardar CSVs]
    ↓ [Insertar en DB]
    ↓
  Esperar 2 minutos
    ↓
Iteración 2 (t=2min)
    ↓ [Ejecutar pipeline]
    ↓ [Actualizar CSVs]
    ↓ [Insertar en DB]
    ↓
  Esperar 2 minutos
    ↓
    ... (continúa)
    ↓
Iteración 10 (t=18min)
    ↓ [Ejecutar pipeline]
    ↓ [Actualizar CSVs]
    ↓ [Insertar en DB]
    ↓
  FIN (Total: 20 minutos)
```

## 📁 Estructura de Archivos del Proyecto

```
ETL-Clima/
│
├── 📄 .env                          # Variables de entorno (API Key)
├── 📄 requirements.txt              # Dependencias de Python
├── 📄 README.md                     # Documentación original
├── 📄 INSTRUCCIONES.md              # Guía de uso (CREADO)
├── 📄 RESUMEN_CAMBIOS.md            # Cambios técnicos (CREADO)
├── 📄 COMO_OBTENER_API_KEY.md       # Guía API Key (CREADO)
├── 📄 ARQUITECTURA.md               # Este archivo (CREADO)
│
├── 📁 venv/                         # Entorno virtual Python
│
├── 📁 app/
│   └── 📄 main.py                   # Dashboard Streamlit [MODIFICADO]
│
├── 📁 config/
│   ├── 📄 cities.csv                # Lista de ciudades
│   └── 📄 settings.yaml             # Configuración del ETL
│
├── 📁 data/
│   ├── 📁 raw/                      # JSONs de respuestas API
│   ├── 📁 processed/                # CSVs procesados [TAREA 1]
│   │   ├── 📄 dim_city.csv          # Ciudades procesadas
│   │   └── 📄 fact_weather.csv      # Datos del clima
│   └── 📄 weather.db                # Base de datos SQLite
│
├── 📁 scripts/
│   ├── 📄 check_setup.py            # Verificar configuración (CREADO)
│   ├── 📄 test_pipeline.py          # Prueba rápida (CREADO)
│   └── 📄 run_loop.py               # Scheduler [TAREA 3] (CREADO)
│
├── 📁 sql/
│   └── 📄 schema.sql                # Esquema de la base de datos
│
└── 📁 src/
    ├── 📄 __init__.py
    │
    ├── 📁 etl/
    │   ├── 📄 extract.py            # Extracción de datos (API)
    │   ├── 📄 transform.py          # Transformación de datos
    │   ├── 📄 load.py               # Carga a base de datos
    │   └── 📄 pipeline.py           # Orquestador ETL [MODIFICADO]
    │
    └── 📁 utils/
        └── 📄 db.py                 # Utilidades de base de datos
```

## 🎯 Componentes Principales

### 1. Extractor (src/etl/extract.py)
- Lee `config/cities.csv`
- Lee `config/settings.yaml`
- Llama a OpenWeatherMap API para cada ciudad
- Guarda respuestas JSON en `data/raw/` (opcional)
- Retorna lista de diccionarios con datos crudos

### 2. Transformador (src/etl/transform.py)
- Procesa respuestas de la API
- Crea dos DataFrames:
  - `dim_city_df`: Ciudades únicas
  - `fact_weather_df`: Datos climáticos con timestamps
- Incluye todas las variables: temp, humidity, **pressure**, **wind_speed**, etc.

### 3. Pipeline (src/etl/pipeline.py) [MODIFICADO - TAREA 1]
- Coordina Extract → Transform → Load
- **NUEVO:** Guarda DataFrames como CSV en `data/processed/`
- Carga datos a SQLite

### 4. Cargador (src/etl/load.py)
- Inserta/actualiza `dim_city` (upsert)
- Inserta `fact_weather` (append)
- Mantiene integridad referencial

### 5. Dashboard (app/main.py) [MODIFICADO - TAREA 2]
- Lee datos de SQLite
- Muestra 4 métricas: temp, humidity, **pressure**, **wind_speed**
- Gráficas interactivas con Streamlit
- Auto-refresh cada 5 minutos

### 6. Scheduler (scripts/run_loop.py) [NUEVO - TAREA 3]
- Ejecuta pipeline cada 2 minutos
- Total: 10 iteraciones (20 minutos)
- Manejo de errores
- Logging detallado

## 🔧 Variables Configurables

### .env
```env
WEATHER_API_KEY=xxx          # API Key de OpenWeatherMap
DATABASE_PATH=data/weather.db # Ruta de la base de datos
```

### config/settings.yaml
```yaml
api:
  base_url: "https://api.openweathermap.org/data/2.5/weather"
  units: "metric"       # Celsius
  lang: "es"            # Español

etl:
  save_raw: true
  raw_path: "data/raw"
  processed_path: "data/processed"

app:
  title: "Clima en nuestras ciudades"
```

### config/cities.csv
```csv
city_name,country,lat,lon
Merida,mx,20.97,-89.62
Mexico City,mx,19.43,-99.13
Monterrey,mx,25.67,-100.31
Guadalajara,mx,20.67,-103.35
```

## 📊 Dashboard - Vista Previa

```
┌─────────────────────────────────────────────────────────────┐
│            Clima en nuestras ciudades                       │
├─────────────────────────────────────────────────────────────┤
│  Selecciona una ciudad: [Merida ▼]                         │
├─────────────────────────────────────────────────────────────┤
│  Datos recientes para Merida                                │
│                                                              │
│  ┌─────────┬─────────┬─────────────┬──────────────┐        │
│  │  Temp   │ Humedad │   Presión   │    Viento    │        │
│  │  25.3°C │   65%   │  1013 hPa   │   3.5 m/s    │        │
│  └─────────┴─────────┴─────────────┴──────────────┘        │
│                                                              │
├─────────────────────────────────────────────────────────────┤
│  Temperatura y Humedad                                      │
│  [Gráfica de líneas con histórico]                         │
│                                                              │
├─────────────────────────────────────────────────────────────┤
│  Presión Atmosférica y Velocidad del Viento                │
│  [Gráfica de líneas con histórico]                         │
│                                                              │
├─────────────────────────────────────────────────────────────┤
│  ▶ Ver datos tabulares                                      │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Comandos de Ejecución Rápida

```powershell
# 1. Verificar configuración
python scripts/check_setup.py

# 2. Prueba rápida (1 ejecución)
python scripts/test_pipeline.py

# 3. Scheduler (10 ejecuciones en 20 min)
python scripts/run_loop.py

# 4. Dashboard (en terminal separada)
streamlit run app/main.py
```

## 📈 Métricas del Proyecto

- **Ciudades monitoreadas:** 4
- **Variables por lectura:** 12+
- **Frecuencia del scheduler:** 2 minutos
- **Duración del scheduler:** 20 minutos
- **Total de lecturas:** 40 (4 ciudades × 10 iteraciones)
- **Variables principales:** temp, humidity, pressure, wind_speed
- **Formato de almacenamiento:** SQLite + CSV

## ✅ Tareas Completadas

1. ✅ **Tarea 1 [30 pts]:** Guardar CSVs en `data/processed/`
2. ✅ **Tarea 2 [30 pts]:** Agregar pressure y wind_speed al dashboard
3. ✅ **Tarea 3 [40 pts]:** Scheduler cada 2 min durante 20 min

---

**Total:** 100 puntos implementados ✨
