# 🚀 GUÍA DE EJECUCIÓN - API de Biodiversidad de Galápagos

## 📋 **DESCRIPCIÓN**
Esta es una API de análisis de biodiversidad que utiliza un **analizador CSV nativo ultra-rápido** para buscar información sobre especies de Galápagos.

## ⚡ **CARACTERÍSTICAS PRINCIPALES**
- 🔍 **Búsqueda inteligente** (ignora tildes, mayúsculas y minúsculas)
- 📁 **Archivo automático** (siempre usa el CSV más reciente)
- ⚡ **Velocidad ultra-rápida** (análisis nativo con pandas)
- 🎯 **Formato híbrido** de respuesta (técnico + user-friendly)

## 🛠️ **REQUISITOS PREVIOS**
- ✅ Windows 10/11
- ✅ Python 3.8+ instalado
- ✅ Entorno virtual ya creado (`venv`)

## 🚀 **PASOS PARA EJECUTAR LA APLICACIÓN**

### **PASO 1: Abrir PowerShell**
```
1. Presiona Windows + R
2. Escribe: powershell
3. Presiona Enter
```

### **PASO 2: Navegar al proyecto**
```powershell
cd "C:\Users\dacor\OneDrive\Desktop\scraping"
```

### **PASO 3: Activar el entorno virtual**
```powershell
.\venv\Scripts\activate
```
**✅ Deberías ver (venv) al inicio de la línea**

### **PASO 4: Verificar que esté activado**
```powershell
# Debería mostrar la ruta del venv
where python
```

### **PASO 5: Ejecutar la aplicación**
```powershell
python -m uvicorn data_scrapper.main2:app --host 0.0.0.0 --port 8001 --reload
```

### **PASO 6: Verificar que funcione**
```
1. Abre tu navegador
2. Ve a: http://localhost:8001
3. Deberías ver la API funcionando
```

## 📝 **COMANDOS COMPLETOS EN SECUENCIA**

```powershell
# 1. Navegar al proyecto
cd "C:\Users\dacor\OneDrive\Desktop\scraping"

# 2. Activar entorno virtual
.\venv\Scripts\activate

# 3. Ejecutar aplicación
python -m uvicorn data_scrapper.main2:app --host 0.0.0.0 --port 8001 --reload
```

## 🌐 **URLS IMPORTANTES**

| Propósito | URL |
|-----------|-----|
| 🏠 **API Principal** | `http://localhost:8001` |
| 📚 **Documentación Swagger** | `http://localhost:8001/docs` |
| 📖 **Documentación ReDoc** | `http://localhost:8001/redoc` |
| 🏥 **Health Check** | `http://localhost:8001/health` |

## 🔍 **EJEMPLOS DE USO**

### **Búsqueda en Animales:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/v1/search/Animales?query=rana" -Method POST
```

### **Búsqueda en Plantas:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/v1/search/Plantas?query=árbol" -Method POST
```

### **Búsqueda en Hongos:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/v1/search/Hongos?query=seta" -Method POST
```

## 🎯 **CATEGORÍAS DISPONIBLES**
- 🌿 **Plantas** - Flora de Galápagos
- 🦎 **Animales** - Fauna de Galápagos  
- 🍄 **Hongos** - Micología de Galápagos
- 🌍 **Grupos_Ecologicos** - Grupos ecológicos

## ❓ **SOLUCIÓN DE PROBLEMAS**

### **Problema: No se activa el entorno virtual**
```powershell
# Solución: Verificar que existe la carpeta venv
dir venv\Scripts\
```

### **Problema: Puerto 8001 ocupado**
```powershell
# Solución: Cambiar puerto
python -m uvicorn data_scrapper.main2:app --host 0.0.0.0 --port 8002 --reload
```

### **Problema: Módulo no encontrado**
```powershell
# Solución: Instalar dependencias
pip install pandas chardet
```

### **Problema: Aplicación no responde**
```powershell
# Solución: Verificar que esté ejecutándose
netstat -an | findstr 8001
```

## 🔧 **COMANDOS ÚTILES**

### **Verificar estado de la API:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/health" -Method GET
```

### **Ver información del CSV:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/v1/csv-info/Animales" -Method GET
```

### **Refrescar cache:**
```powershell
Invoke-WebRequest -Uri "http://localhost:8001/api/v1/refresh-cache" -Method POST
```

## 📊 **ESTRUCTURA DE RESPUESTA**

La API devuelve respuestas en formato JSON con:

```json
{
  "status": "success",
  "query": "rana",
  "query_normalizada": "rana",
  "category": "Animales",
  "found": true,
  "total_encontrados": 3,
  "archivo_analizado": "animales_2024.csv",
  "resultados": [...],
  "resumen": {
    "búsqueda_completada": true,
    "total_registros_archivo": 1500,
    "tiempo_procesamiento": "instantáneo",
    "metodo": "CSV nativo (pandas) - búsqueda inteligente",
    "caracteristicas_busqueda": [
      "Ignora tildes y acentos",
      "Ignora mayúsculas y minúsculas",
      "Búsqueda en múltiples columnas",
      "Cache inteligente para archivos"
    ]
  }
}
```

## 🎉 **¡LISTO!**

Siguiendo estos pasos, tu aplicación debería estar funcionando perfectamente en:
**http://localhost:8001**

## 📞 **SOPORTE**

Si tienes problemas:
1. **Verifica que sigas los pasos exactamente**
2. **Revisa que el entorno virtual esté activado**
3. **Confirma que no haya errores en la consola**

**¡Disfruta usando tu API de biodiversidad!** 🌱🦎🍄
