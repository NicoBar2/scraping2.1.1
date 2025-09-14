# 🌱 API de Scraping de Biodiversidad de Galápagos

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📖 Descripción

Esta aplicación es una **API REST completa** desarrollada en FastAPI que automatiza la extracción, procesamiento y análisis de datos de biodiversidad de las Islas Galápagos desde la [Fundación Darwin](https://datazone.darwinfoundation.org/).

### 🎯 Propósito Principal

- **🌐 Web Scraping Automatizado**: Extrae datos de biodiversidad de múltiples fuentes
- **📊 Procesamiento de Datos**: Limpia, combina y estructura información taxonómica
- **💾 Almacenamiento Inteligente**: Guarda datos en archivos CSV organizados por categorías
- **🔍 Análisis de Datos Ultra-Rápido**: Búsqueda instantánea con analizador CSV nativo
- **📥 Descarga de Archivos**: Permite descargar los archivos más recientes
- **🧠 Inteligencia Automática**: Detecta automáticamente el archivo CSV más reciente

### 🌍 Categorías de Biodiversidad Soportadas

| Categoría | Descripción | Registros Estimados |
|-----------|-------------|-------------------|
| **🌿 Plantas** | Flora de Galápagos | 107,974+ |
| **🦎 Animales** | Fauna de Galápagos | 100,000+ |

| **🍄 Hongos** | Hongos de Galápagos | 50,000+ |
| **🌍 Grupos Ecológicos** | Grupos ecológicos | Variable |

## 🏗️ Arquitectura de la Aplicación

```
📁 data_scrapper/
├── 🚀 app.py              # Aplicación principal FastAPI
├── 🛣️ router/             # Definición de endpoints
│   └── router.py         # Todos los endpoints de la API
├── 🕷️ scrapper/           # Lógica de web scraping
│   ├── scrape.py         # Orquestador principal
│   └── impl/             # Implementaciones específicas
│       ├── fetch.py      # Descarga de archivos
│       ├── clean.py      # Limpieza de datos
│       └── utils.py      # Utilidades
├── 📊 models.py           # Modelos Pydantic para validación
├── 🔧 enums.py            # Enumeraciones del sistema
└── 📋 requirements.txt    # Dependencias del proyecto
```

## 🚀 Características Principales

### ✨ **Funcionalidades Clave**

- **🔄 Scraping Asíncrono**: No bloquea la API durante la extracción
- **⏱️ Timeout Inteligente**: 5 minutos máximo por operación de scraping
- **📁 Organización Automática**: Archivos CSV organizados por categorías
- **🔍 Búsqueda Ultra-Rápida**: Analizador CSV nativo con búsquedas instantáneas
- **🧠 Inteligencia Automática**: Detecta automáticamente archivos CSV más recientes
- **📊 Cache Inteligente**: Optimiza el rendimiento con cache automático
- **📚 Documentación Automática**: Swagger/ReDoc integrado
- **🌐 Endpoints Específicos**: URLs directas para cada categoría

### 🎨 **Interfaz de Usuario**

- **📖 Swagger UI**: Documentación interactiva en `/docs`
- **📚 ReDoc**: Documentación alternativa en `/redoc`
- **🎨 Tema Personalizado**: Interfaz blanca y moderna
- **📱 Responsive**: Compatible con dispositivos móviles

## 🛠️ Instalación y Configuración

### 📋 **Prerrequisitos**

- Python 3.8 o superior
- Navegador Chrome (para Selenium)
- Conexión a Internet estable
- Mínimo 4GB RAM recomendado

### 🔧 **Instalación Paso a Paso**

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd scraping
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   cd data_scrapper
   pip install -r requirements.txt
   ```

4. **Verificar instalación**
   ```bash
   python -c "from app import app; print('✅ Aplicación importada correctamente')"
   ```

### 🚀 **Ejecutar la Aplicación**

```bash
# Desde el directorio data_scrapper
uvicorn app:app --host 0.0.0.0 --port 8001 --reload
```

La API estará disponible en: **http://localhost:8001**

## 📚 Documentación de la API

### 🔗 **Endpoints Principales**

#### **1. 🌿 Scraping (Generación de CSVs)**

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/api/v1/scrape?category={categoria}` | Scraping general por categoría |
| `POST` | `/api/v1/scrape/plantas` | Scraping específico de plantas |
| `POST` | `/api/v1/scrape/animales` | Scraping específico de animales |
| `POST` | `/api/v1/scrape/hongos` | Scraping específico de hongos |
| `POST` | `/api/v1/scrape/grupos` | Scraping específico de grupos ecológicos |

#### **2. 📊 Análisis (CSV a JSON)**

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/v1/analyze/{categoria}` | Análisis general por categoría |
| `GET` | `/api/v1/analyze/plantas` | Análisis directo de plantas |
| `GET` | `/api/v1/analyze/animales` | Análisis directo de animales |
| `GET` | `/api/v1/analyze/hongos` | Análisis directo de hongos |
| `GET` | `/api/v1/analyze/grupos` | Análisis directo de grupos ecológicos |

#### **3. 📥 Descarga de Archivos**

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/v1/download/{categoria}/latest` | Descarga del CSV más reciente |

#### **4. 🏥 Estado y Documentación**

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/api/v1/` | Estado de salud de la API |
| `GET` | `/docs` | Documentación Swagger |
| `GET` | `/redoc` | Documentación ReDoc |

### 🔄 **Flujo de Trabajo Recomendado**

```
1️⃣ POST /scrape/plantas     → Genera CSV de plantas
2️⃣ GET /analyze/plantas      → Lee CSV y retorna JSON
3️⃣ GET /download/Plantas/latest → Descarga CSV
```

## 💻 Ejemplos de Uso

### **🌿 Ejemplo: Scraping de Plantas**

```bash
# Generar CSV de plantas
curl -X POST "http://localhost:8001/api/v1/scrape/plantas"

# Respuesta esperada:
{
  "status": "success",
  "message": "Scraping completado exitosamente",
  "file_path": "Plantas/Plantas_combined.csv",
  "records_processed": 107974,
  "timestamp": "2024-01-27T22:30:00Z"
}
```

### **📊 Ejemplo: Análisis de Datos**

```bash
# Obtener datos de plantas en JSON
curl -X GET "http://localhost:8001/api/v1/analyze/plantas"

# Respuesta: Array de objetos PlantData
[
  {
    "text": "Opuntia galapageia",
    "iucn_status": "LC",
    "family": "Cactaceae",
    "genus": "Opuntia",
    "english_common_name": "Galapagos Prickly Pear",
    "spanish_common_name": "Tuna de Galápagos"
  }
]
```

### **📥 Ejemplo: Descarga de Archivo**

```bash
# Descargar CSV más reciente de plantas
curl -X GET "http://localhost:8001/api/v1/download/Plantas/latest" -o plantas.csv
```

## 🔧 Configuración Avanzada

### **⚙️ Variables de Entorno**

```bash
# Puerto de la aplicación
PORT=8001

# Host de la aplicación
HOST=0.0.0.0

# Timeout para scraping (segundos)
SCRAPING_TIMEOUT=300

# Número máximo de workers
MAX_WORKERS=4
```

### **🕷️ Configuración de Selenium**

```python
# En scrapper/scrape.py
CHROME_OPTIONS = [
    "--headless",           # Ejecutar sin interfaz gráfica
    "--no-sandbox",         # Para entornos Docker
    "--disable-dev-shm-usage",
    "--disable-gpu",
    "--window-size=1920,1080"
]
```

## 🧪 Testing

### **🔍 Ejecutar Tests**

```bash
# Instalar dependencias de testing
pip install pytest pytest-asyncio httpx

# Ejecutar tests
pytest

# Con cobertura
pytest --cov=data_scrapper
```

### **📊 Tests Disponibles**

- **Unit Tests**: Funciones individuales
- **Integration Tests**: Endpoints de la API
- **Performance Tests**: Tiempos de respuesta
- **Error Handling Tests**: Manejo de errores

## 🚨 Solución de Problemas

### **❌ Errores Comunes**

#### **1. Error de Selenium**
```
Message: unknown error: Chrome failed to start
```
**Solución**: Verificar que Chrome esté instalado y actualizado

#### **2. Timeout en Scraping**
```
Error: timeout excedido
```
**Solución**: Verificar conexión a Internet y aumentar timeout

#### **3. Error de Memoria**
```
MemoryError: Unable to allocate array
```
**Solución**: Aumentar RAM disponible o procesar en lotes más pequeños

### **🔧 Debugging**

```bash
# Ejecutar con logs detallados
uvicorn app:app --log-level debug

# Ver logs en tiempo real
tail -f logs/app.log
```

## 📈 Monitoreo y Logs

### **📊 Métricas Disponibles**

- **Tiempo de respuesta** por endpoint
- **Número de registros** procesados
- **Tamaño de archivos** generados
- **Errores** y excepciones
- **Uso de memoria** y CPU

### **📝 Logs del Sistema**

```
[INFO] 2024-01-27 22:30:00 - Scraping iniciado para Plantas
[INFO] 2024-01-27 22:32:15 - 107,974 registros procesados
[INFO] 2024-01-27 22:32:20 - Archivo guardado: Plantas/Plantas_combined.csv
```

## 🔒 Seguridad

### **🛡️ Medidas Implementadas**

- **Validación de entrada**: Modelos Pydantic
- **Sanitización de datos**: Limpieza de datos de entrada
- **Timeouts**: Prevención de ataques DoS
- **Logs de auditoría**: Registro de todas las operaciones

### **⚠️ Consideraciones**

- La API está diseñada para uso interno/desarrollo
- No incluye autenticación por defecto
- Implementar rate limiting para producción
- Considerar HTTPS para entornos de producción

## 🚀 Despliegue

### **🐳 Docker**

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8001

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8001"]
```

### **☁️ Cloud Deployment**

- **Heroku**: Compatible con requirements.txt
- **AWS Lambda**: Con adaptadores para FastAPI
- **Google Cloud Run**: Despliegue serverless
- **Azure App Service**: Despliegue tradicional

## 🤝 Contribución

### **📝 Cómo Contribuir**

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### **🔍 Áreas de Mejora**

- [ ] Implementar cache Redis
- [ ] Agregar autenticación JWT
- [ ] Implementar rate limiting
- [ ] Agregar más categorías de biodiversidad
- [ ] Optimizar algoritmos de scraping
- [ ] Implementar tests de integración

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

## 🎯 Resumen Ejecutivo

Esta API automatiza completamente el proceso de extracción y análisis de datos de biodiversidad de Galápagos, proporcionando:

- **🔄 Automatización completa** del web scraping
- **📊 Procesamiento inteligente** de grandes volúmenes de datos
- **💾 Almacenamiento organizado** en formato CSV
- **🔍 Análisis estructurado** con salida JSON
- **📥 Descarga fácil** de archivos actualizados
- **📚 Documentación completa** y fácil de usar

**Perfecta para investigadores, biólogos, y desarrolladores que necesiten acceder a datos actualizados de biodiversidad de Galápagos de manera programática y eficiente.**

---

*Última actualización: Enero 2024*
*Versión: 2.0.0*
