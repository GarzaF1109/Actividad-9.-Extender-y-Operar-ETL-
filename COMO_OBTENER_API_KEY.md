# 🔑 Cómo Obtener tu API Key de OpenWeatherMap

## Paso 1: Crear una Cuenta

1. Ve a [https://openweathermap.org](https://openweathermap.org)
2. Haz clic en "Sign In" (arriba a la derecha)
3. Haz clic en "Create an Account"
4. Llena el formulario con:
   - Username (nombre de usuario)
   - Email (correo electrónico)
   - Password (contraseña)
   - Acepta los términos y condiciones
5. Haz clic en "Create Account"

## Paso 2: Verificar tu Email

1. Revisa tu correo electrónico
2. Busca el email de OpenWeatherMap
3. Haz clic en el enlace de verificación

## Paso 3: Obtener la API Key

1. Inicia sesión en [https://openweathermap.org](https://openweathermap.org)
2. Haz clic en tu nombre de usuario (arriba a la derecha)
3. Selecciona "My API keys" del menú desplegable
4. Verás una API Key por defecto ya generada
   - Si no la ves, haz clic en "Generate" o "Create Key"
5. **Copia la API Key** (una cadena de texto como: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`)

## Paso 4: Configurar el Proyecto

1. Abre el archivo `.env` en la raíz del proyecto ETL-Clima
2. Busca esta línea:
   ```
   WEATHER_API_KEY=tu_api_key_aqui
   ```
3. Reemplaza `tu_api_key_aqui` con tu API Key real:
   ```
   WEATHER_API_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
   ```
4. **Guarda el archivo**

## Paso 5: Verificar la Configuración

Ejecuta el script de verificación:

```powershell
python scripts/check_setup.py
```

Deberías ver:
```
✓ WEATHER_API_KEY está configurada
  Longitud: 32 caracteres
  Primeros 8 caracteres: a1b2c3d4...
```

## ⚠️ Notas Importantes

### La API Key puede tardar en activarse
- Después de crear tu cuenta, la API Key puede tardar **hasta 2 horas** en activarse
- Si recibes errores de "Invalid API Key" o "401 Unauthorized", espera un poco y vuelve a intentar
- La activación normalmente toma entre 10-30 minutos

### Plan Gratuito
- El plan gratuito permite:
  - 60 llamadas por minuto
  - 1,000,000 llamadas por mes
- Es más que suficiente para este proyecto

### Seguridad
- **NO compartas tu API Key** públicamente
- **NO subas el archivo `.env`** a GitHub o repositorios públicos
- El archivo `.gitignore` ya incluye `.env` para proteger tu clave

## 🧪 Probar la API Key Manualmente

Puedes probar tu API Key directamente en el navegador:

```
https://api.openweathermap.org/data/2.5/weather?lat=19.43&lon=-99.13&appid=TU_API_KEY_AQUI&units=metric&lang=es
```

Reemplaza `TU_API_KEY_AQUI` con tu API Key real.

Si funciona, verás datos del clima de la Ciudad de México en formato JSON.

## ❓ Solución de Problemas

### Error: "Invalid API key"
- Verifica que copiaste la API Key completa
- Espera 10-30 minutos después de crear la cuenta
- Asegúrate de que no haya espacios antes o después de la clave

### Error: "401 Unauthorized"
- Tu API Key aún no está activada
- Espera hasta 2 horas desde que creaste tu cuenta

### Error: "WEATHER_API_KEY no está definida"
- Verifica que guardaste el archivo `.env`
- Asegúrate de que el archivo esté en la raíz del proyecto
- No debe haber espacios alrededor del signo `=`

## ✅ Una Vez Configurada

Cuando tu API Key esté configurada y funcionando:

1. Ejecuta una prueba rápida:
   ```powershell
   python scripts/test_pipeline.py
   ```

2. Si funciona, puedes ejecutar el scheduler:
   ```powershell
   python scripts/run_loop.py
   ```

3. Y abrir el dashboard:
   ```powershell
   streamlit run app/main.py
   ```

---

**¡Importante!** La API Key es **gratuita** y no requiere tarjeta de crédito. Solo necesitas un email válido para crear la cuenta.
