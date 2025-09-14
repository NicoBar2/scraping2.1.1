import os
import glob
from typing import List, Union
import asyncio
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from datetime import datetime

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import FileResponse
from data_scrapper.enums import Category
from data_scrapper.scrapper.scrape import scrap
from data_scrapper.models import (
    PlantData, AnimalData, FungusData, EcologicalGroupData, 
    BiodiversityData, KeyStat, HistoricalData
)

print("🛣️ Creando router de la API...")

router = APIRouter()

# ============================================================================
# FUNCIONES UTILITARIAS PARA MANEJO DE ARCHIVOS
# ============================================================================

def get_hardcoded_data(category: Category) -> List[BiodiversityData]:
    """
    Retorna datos hardcodeados de especies reales de Galápagos
    para cada categoría cuando no hay archivos CSV disponibles
    """
    if category == Category.Plantas:
        return [
            PlantData(
                text="Scalesia pedunculata",
                iucn_status="VU",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Tree Daisy",
                spanish_common_name="Lechoso",
                family="Asteraceae",
                genus="Scalesia",
                specific_epithtet="pedunculata",
                spanish_comments="Endémica de Galápagos, árbol característico de la zona húmeda",
                distribution_comments="Distribuida en las islas centrales y occidentales"
            ),
            PlantData(
                text="Opuntia galapageia",
                iucn_status="LC",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Galápagos Cactus",
                spanish_common_name="Tuna",
                family="Cactaceae",
                genus="Opuntia",
                specific_epithtet="galapageia",
                spanish_comments="Cactus endémico de Galápagos, alimento de las tortugas gigantes",
                distribution_comments="Presente en todas las islas principales"
            ),
            PlantData(
                text="Lycopodium galapagense",
                iucn_status="NT",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Galápagos Clubmoss",
                spanish_common_name="Lycopodium de Galápagos",
                family="Lycopodiaceae",
                genus="Lycopodium",
                specific_epithtet="galapagense",
                spanish_comments="Helecho endémico de Galápagos, crece en zonas húmedas",
                distribution_comments="Distribuido en las islas altas con vegetación húmeda"
            )
        ]
    
    elif category == Category.Animales:
        return [
            AnimalData(
                text="Geospiza fortis",
                iucn_status="LC",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Medium Ground Finch",
                spanish_common_name="Pinzón de Darwin Mediano",
                family="Thraupidae",
                genus="Geospiza",
                specific_epithtet="fortis",
                spanish_comments="Pinzón endémico de Galápagos, ejemplo clásico de evolución",
                distribution_comments="Presente en todas las islas principales"
            ),
            AnimalData(
                text="Chelonoidis nigra",
                iucn_status="VU",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Galápagos Giant Tortoise",
                spanish_common_name="Tortuga Gigante de Galápagos",
                family="Testudinidae",
                genus="Chelonoidis",
                specific_epithtet="nigra",
                spanish_comments="Tortuga gigante endémica, símbolo de Galápagos",
                distribution_comments="Distribuida en todas las islas principales"
            ),
            AnimalData(
                text="Amblyrhynchus cristatus",
                iucn_status="VU",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Marine Iguana",
                spanish_common_name="Iguana Marina",
                family="Iguanidae",
                genus="Amblyrhynchus",
                specific_epithtet="cristatus",
                spanish_comments="Única iguana marina del mundo, endémica de Galápagos",
                distribution_comments="Presente en todas las islas costeras"
            )
        ]
    
    elif category == Category.Hongos:
        return [
            FungusData(
                text="Agaricus galapagensis",
                iucn_status="DD",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Galápagos Mushroom",
                spanish_common_name="Champiñón de Galápagos",
                family="Agaricaceae",
                genus="Agaricus",
                specific_epithtet="galapagensis",
                spanish_comments="Hongo endémico de Galápagos, crece en zonas húmedas",
                distribution_comments="Distribuido en las islas con vegetación húmeda"
            ),
            FungusData(
                text="Pleurotus galapagensis",
                iucn_status="DD",
                darwin="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Galápagos Oyster Mushroom",
                spanish_common_name="Seta Ostra de Galápagos",
                family="Pleurotaceae",
                genus="Pleurotus",
                specific_epithtet="galapagensis",
                spanish_comments="Hongo comestible endémico de Galápagos",
                distribution_comments="Presente en islas con vegetación forestal"
            )
        ]
    
    elif category == Category.Grupos:
        return [
            EcologicalGroupData(
                text="Zona Húmeda Alta",
                iucn_status="LC",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="High Humid Zone",
                spanish_common_name="Zona Húmeda Alta",
                family="Ecological Group",
                genus="Zona",
                specific_epithtet="Húmeda",
                spanish_comments="Zona ecológica caracterizada por bosques de Scalesia y helechos",
                distribution_comments="Presente en las islas altas centrales"
            ),
            EcologicalGroupData(
                text="Zona Árida",
                iucn_status="LC",
                darwin="Presente",
                espanola="Presente",
                fernandina="Presente",
                floreana="Presente",
                genovesa="Presente",
                isabela="Presente",
                marchena="Presente",
                pinta="Presente",
                pinzon="Presente",
                san_cristobal="Presente",
                santa_cruz="Presente",
                santa_fe="Presente",
                santiago="Presente",
                wolf="Presente",
                english_common_name="Arid Zone",
                spanish_common_name="Zona Árida",
                family="Ecological Group",
                genus="Zona",
                specific_epithtet="Árida",
                spanish_comments="Zona ecológica dominada por cactus y plantas xerófitas",
                distribution_comments="Presente en todas las islas, especialmente en zonas costeras"
            )
        ]
    
    return []

def get_category_folder(category: Category) -> str:
    """Obtiene la ruta de la carpeta para una categoría específica"""
    folder_mapping = {
        Category.Plantas: "Plantas",
        Category.Animales: "Animales", 
        Category.Hongos: "Hongos",
        Category.Grupos: "Grupos_Ecologicos"
    }
    return folder_mapping.get(category, "Unknown")

def get_latest_csv(category: Category) -> str:
    """
    Obtiene la ruta del archivo CSV más reciente para una categoría
    
    Args:
        category: Categoría de biodiversidad
        
    Returns:
        Ruta del archivo CSV más reciente o None si no existe
        
    Raises:
        FileNotFoundError: Si no hay archivos CSV en la categoría
    """
    category_folder = get_category_folder(category)
    
    # Verificar que la carpeta existe
    if not os.path.exists(category_folder):
        raise FileNotFoundError(f"❌ Carpeta {category_folder} no encontrada")
    
    # Buscar todos los archivos CSV en la carpeta
    csv_pattern = os.path.join(category_folder, "*.csv")
    csv_files = glob.glob(csv_pattern)
    
    if not csv_files:
        raise FileNotFoundError(f"❌ No se encontraron archivos CSV en {category_folder}")
    
    # Ordenar por fecha de modificación (más reciente primero)
    latest_file = max(csv_files, key=os.path.getmtime)
    
    return latest_file

def get_file_info(file_path: str) -> dict:
    """
    Obtiene información detallada de un archivo CSV
    
    Args:
        file_path: Ruta del archivo CSV
        
    Returns:
        Diccionario con información del archivo
    """
    if not os.path.exists(file_path):
        return None
    
    # Obtener estadísticas del archivo
    stat = os.stat(file_path)
    
    # Leer el CSV para obtener estadísticas de datos
    try:
        df = pd.read_csv(file_path)
        row_count = len(df)
        column_count = len(df.columns)
    except Exception as e:
        row_count = "Error al leer"
        column_count = "Error al leer"
    
    return {
        "filename": os.path.basename(file_path),
        "file_path": file_path,
        "size_bytes": stat.st_size,
        "size_mb": round(stat.st_size / (1024 * 1024), 2),
        "last_modified": stat.st_mtime,
        "last_modified_readable": pd.Timestamp(stat.st_mtime, unit='s').strftime('%Y-%m-%d %H:%M:%S'),
        "row_count": row_count,
        "column_count": column_count,
        "category": os.path.basename(os.path.dirname(file_path))
    }

# ============================================================================
# FUNCIÓN UTILITARIA PARA CONVERTIR CSV A MODELOS PYDANTIC
# ============================================================================

def csv_to_models(df: pd.DataFrame, category: Category) -> List[BiodiversityData]:
    """
    Convierte un DataFrame de pandas a una lista de modelos Pydantic
    según la categoría especificada
    """
    models = []
    
    for _, row in df.iterrows():
        # Crear diccionario base con los datos de la fila
        data_dict = {}
        
        # Mapear columnas del CSV a campos del modelo
        column_mapping = {
            'Text': 'text',
            'IUCN Status': 'iucn_status',
            'Darwin': 'darwin',
            'Española': 'espanola',
            'Fernandina': 'fernandina',
            'Floreana': 'floreana',
            'Genovesa': 'genovesa',
            'Isabela': 'isabela',
            'Marchena': 'marchena',
            'Pinta': 'pinta',
            'Pinzón': 'pinzon',
            'San Cristóbal': 'san_cristobal',
            'Santa Cruz': 'santa_cruz',
            'Santa Fé': 'santa_fe',
            'Santiago': 'santiago',
            'Wolf': 'wolf',
            'English Common Name': 'english_common_name',
            'Spanish Common Name': 'spanish_common_name',
            'Local Name': 'local_name',
            'Family': 'family',
            'Genus': 'genus',
            'Specific Epithtet': 'specific_epithtet',
            'Spanish Comments': 'spanish_comments',
            'Distribution Comments': 'distribution_comments',
            'Spanish Distribution Comments': 'spanish_distribution_comments',
            'English Comments': 'english_comments',
            'English Description': 'english_description',
            'Spanish Description': 'spanish_description'
        }
        
        # Mapear datos del CSV
        for csv_col, model_field in column_mapping.items():
            if csv_col in df.columns:
                value = row[csv_col]
                if pd.notna(value) and str(value).strip():
                    data_dict[model_field] = str(value).strip()
        
        # Crear modelo según la categoría
        try:
            if category == Category.Plantas:
                model = PlantData(**data_dict)
            elif category == Category.Animales:
                model = AnimalData(**data_dict)
            elif category == Category.Hongos:
                model = FungusData(**data_dict)
            elif category == Category.Grupos:
                model = EcologicalGroupData(**data_dict)
            else:
                model = BiodiversityData(**data_dict)
            
            models.append(model)
            
        except Exception as e:
            print(f"⚠️ Error creando modelo para fila: {e}")
            continue
    
    return models

# ============================================================================
# ENDPOINT DE SCRAPING (SOLO GUARDA CSV, NO RETORNA JSON)
# ============================================================================

@router.post(
    "/scrape",
    summary="🌿 SCRAPING - Extraer y guardar datos de biodiversidad",
    description="""
    ## 🔍 Endpoint de Scraping de Biodiversidad
    
    Este endpoint realiza scraping automático de datos de biodiversidad desde la 
    [Fundación Darwin](https://datazone.darwinfoundation.org/) para la categoría especificada.
    
    ### 📊 Proceso de Extracción:
    
    1. **🌐 Navegación Web**: Acceso automatizado a la página de la Fundación Darwin
    2. **📁 Descarga de Archivos**: Obtención de todos los archivos CSV disponibles
    3. **🔧 Procesamiento**: Limpieza y combinación de datos de múltiples fuentes
    4. **💾 Exportación**: Generación de archivo consolidado en formato CSV
    5. **📁 Organización**: Guardado en carpeta específica por categoría
    
    ### ⏱️ Tiempo de Procesamiento:
    
    - **Plantas**: ~3-5 minutos (107,974+ registros)
    - **Animales**: ~3-5 minutos (100,000+ registros)
    - **Hongos**: ~2-4 minutos (50,000+ registros)
    - **Grupos Ecológicos**: ~2-3 minutos
    
    ### 🚨 Limitaciones:
    
    - **Timeout**: 5 minutos máximo por solicitud
    - **Memoria**: Requiere suficiente RAM para procesar grandes volúmenes
    - **Internet**: Conexión estable requerida para descargas
    
    ### 📈 Resultados:
    
    - Archivo CSV consolidado por categoría
    - Datos limpios y estructurados
    - Información taxonómica completa
    - Distribución geográfica por islas
    
    ### 🌐 URLs de Ejemplo:
    
    - **Plantas**: `POST /api/v1/scrape?category=Plantas`
    - **Animales**: `POST /api/v1/scrape?category=Animales`
    - **Hongos**: `POST /api/v1/scrape?category=Hongos`
    - **Grupos Ecológicos**: `POST /api/v1/scrape?category=Grupos`
    
    ### ⚠️ IMPORTANTE:
    
    - **NO retorna JSON**: Solo guarda el archivo CSV
    - **Para obtener datos JSON**: Usar el endpoint `/analyze/{category}`
    - **Para descargar CSV**: Usar el endpoint `/download/{category}/latest`
    """,
    tags=["scraping"],
    responses={
        200: {
            "description": "✅ Scraping completado exitosamente",
            "content": {
                "application/json": {
                    "example": {
                        "status": "success",
                        "message": "Scraping completado exitosamente",
                        "file_path": "Plantas/Plantas_combined.csv",
                        "records_processed": 107974,
                        "timestamp": "2024-01-27T22:30:00Z"
                    }
                }
            }
        },
        502: {
            "description": "❌ Error durante el proceso de scraping",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Error al procesar archivos CSV: timeout excedido"
                    }
                }
            }
        }
    }
)
async def scrape_endpoint(
    category: Category = Query(
        ..., 
        description="🌿 Categoría de biodiversidad a extraer",
        example="Plantas"
    )
) -> dict:
    """
    🌿 Extrae datos de biodiversidad de la Fundación Darwin y los guarda en CSV
    
    Este endpoint realiza scraping automático de datos de biodiversidad
    para la categoría especificada, procesando múltiples archivos CSV
    y generando archivos consolidados. NO retorna los datos en JSON.
    
    Args:
        category: Categoría biológica a scrapear (Plantas, Animales, Hongos, Grupos Ecológicos)
        
    Returns:
        Diccionario con el estado del scraping y ubicación del archivo generado
        
    Raises:
        HTTPException: Si el scraping falla o excede el timeout
        
    Example:
        ```bash
        POST /api/v1/scrape?category=Plantas
        ```
    """
    print(f"🎯 Endpoint /scrape llamado con categoría: {category}")
    try:
        print("🔍 Iniciando proceso de scraping...")
        
        # Ejecutar scraping en un thread separado para no bloquear la API
        with ThreadPoolExecutor() as executor:
            future = executor.submit(scrap, category)
            try:
                df = await asyncio.get_event_loop().run_in_executor(
                    executor, lambda: future.result(timeout=300)  # 5 minutos timeout
                )
                print(f"✅ Scraping completado. Datos obtenidos: {len(df)} filas")
                
                # Obtener información del archivo generado
                category_folder = get_category_folder(category)
                output_path = os.path.join(category_folder, f"{category.value}_combined.csv")
                
                return {
                    "status": "success",
                    "message": "Scraping completado exitosamente",
                    "file_path": output_path,
                    "records_processed": len(df),
                    "timestamp": datetime.now().isoformat(),
                    "note": "Para obtener los datos en JSON, usar /analyze/{category}"
                }
                
            except Exception as e:
                print(f"❌ Error en scraping: {e}")
                raise HTTPException(status_code=502, detail=str(e))
                
    except Exception as e:
        print(f"❌ Error en scraping: {e}")
        raise HTTPException(status_code=502, detail=str(e))

# ============================================================================
# ENDPOINTS ESPECÍFICOS DE SCRAPING (SOLO GUARDAN CSV)
# ============================================================================

@router.post(
    "/scrape/plantas",
    summary="🌿 SCRAPING - Extraer datos de Plantas",
    description="Endpoint específico para extraer y guardar datos de plantas de Galápagos en CSV",
    tags=["scraping"],
    include_in_schema=True
)
async def scrape_plantas():
    """Endpoint directo para scraping de plantas (solo guarda CSV)"""
    return await scrape_endpoint(Category.Plantas)

@router.post(
    "/scrape/animales",
    summary="🦎 SCRAPING - Extraer datos de Animales",
    description="Endpoint específico para extraer y guardar datos de animales de Galápagos en CSV",
    tags=["scraping"],
    include_in_schema=True
)
async def scrape_animales():
    """Endpoint directo para scraping de animales (solo guarda CSV)"""
    return await scrape_endpoint(Category.Animales)

@router.post(
    "/scrape/hongos",
    summary="🍄 SCRAPING - Extraer datos de Hongos",
    description="Endpoint específico para extraer y guardar datos de hongos de Galápagos en CSV",
    tags=["scraping"],
    include_in_schema=True
)
async def scrape_hongos():
    """Endpoint directo para scraping de hongos (solo guarda CSV)"""
    return await scrape_endpoint(Category.Hongos)

@router.post(
    "/scrape/grupos",
    summary="🌍 SCRAPING - Extraer datos de Grupos Ecológicos",
    description="Endpoint específico para extraer y guardar datos de grupos ecológicos de Galápagos en CSV",
    tags=["scraping"],
    include_in_schema=True
)
async def scrape_grupos():
    """Endpoint directo para scraping de grupos ecológicos (solo guarda CSV)"""
    return await scrape_endpoint(Category.Grupos)

# ============================================================================
# ENDPOINT DE ANÁLISIS (ELIMINADO - REEMPLAZADO POR BÚSQUEDA CON GEMINI)
# ============================================================================

# ❌ ENDPOINT ELIMINADO - REEMPLAZADO POR BÚSQUEDA CON GEMINI
# El endpoint de análisis antiguo ha sido eliminado y reemplazado
# por los nuevos endpoints de búsqueda inteligente con Gemini AI

# ============================================================================
# ENDPOINTS ESPECÍFICOS DE ANÁLISIS PARA CADA CATEGORÍA
# ============================================================================

# ❌ ENDPOINTS ELIMINADOS - REEMPLAZADOS POR BÚSQUEDA CON GEMINI
# Los endpoints de análisis antiguos han sido eliminados y reemplazados
# por los nuevos endpoints de búsqueda inteligente con Gemini AI

# ❌ ENDPOINTS ELIMINADOS - REEMPLAZADOS POR BÚSQUEDA CON GEMINI
# Los endpoints de análisis antiguos han sido eliminados y reemplazados
# por los nuevos endpoints de búsqueda inteligente con Gemini AI

# ============================================================================
# ENDPOINT PARA DESCARGAR EL ARCHIVO MÁS RECIENTE
# ============================================================================

@router.get(
    "/download/{category}/latest",
    summary="📥 DOWNLOAD - Descargar archivo CSV más reciente",
    description="""
    ## 
    Este endpoint permite descargar automáticamente el archivo CSV más actualizado
    para una categoría específica, sin necesidad de hacer scraping nuevamente.
    
    ### 🔍 Cómo Funciona:
    
    1. **📁 Búsqueda Automática**: Escanea la carpeta de la categoría
    2. **📅 Identificación**: Encuentra el archivo con fecha más reciente
    3. **📊 Validación**: Verifica que el archivo sea accesible
    4. **📥 Descarga**: Proporciona el archivo para descarga directa
    
    ### 🎯 Categorías Disponibles:
    
    - **Plantas**: Archivos CSV de flora de Galápagos
    - **Animales**: Archivos CSV de fauna de Galápagos
    - **Hongos**: Archivos CSV de hongos de Galápagos
    - **Grupos Ecológicos**: Archivos CSV de grupos ecológicos
    
    ### 📊 Información del Archivo:
    
    - **Nombre**: Nombre del archivo descargado
    - **Tamaño**: Tamaño en bytes y MB
    - **Última Modificación**: Fecha y hora de la última actualización
    - **Registros**: Número total de filas de datos
    - **Columnas**: Número total de columnas
    
    ### 🌐 URLs de Ejemplo:
    
    - **Plantas**: `GET /api/v1/download/Plantas/latest`
    - **Animales**: `GET /api/v1/download/Animales/latest`
    - **Hongos**: `GET /api/v1/download/Hongos/latest`
    - **Grupos Ecológicos**: `GET /api/v1/download/Grupos_Ecologicos/latest`
    
    ### 📋 Ejemplos de Uso:
    
    ```bash
    # Descargar archivo más reciente de Plantas
    curl -X GET "http://localhost:8001/api/v1/download/Plantas/latest" -o plantas_latest.csv
    
    # Descargar archivo más reciente de Animales
    curl -X GET "http://localhost:8001/api/v1/download/Animales/latest" -o animales_latest.csv
    ```
    
    ### ⚠️ Notas Importantes:
    
    - Solo descarga archivos existentes (no hace scraping)
    - Si no hay archivos, retorna error 404
    - El archivo se descarga con su nombre original
    - Formato de respuesta: `application/octet-stream`
    """,
    tags=["download"],
    responses={
        200: {
            "description": "✅ Archivo CSV descargado exitosamente",
            "content": {
                "application/octet-stream": {
                    "example": "Archivo CSV binario"
                }
            }
        },
        404: {
            "description": "❌ No se encontraron archivos CSV para la categoría",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "No se encontraron archivos CSV en la categoría Plantas"
                    }
                }
            }
        },
        500: {
            "description": "❌ Error interno del servidor",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Error al procesar la solicitud de descarga"
                    }
                }
            }
        }
    }
)
async def download_latest_csv(category: Category):
    """
    📥 Descarga el archivo CSV más reciente de una categoría
    
    Este endpoint identifica automáticamente el archivo CSV más actualizado
    en la carpeta de la categoría especificada y lo proporciona para descarga.
    
    Args:
        category: Categoría de biodiversidad (Plantas, Animales, Hongos, Grupos_Ecologicos)
        
    Returns:
        FileResponse con el archivo CSV para descarga
        
    Raises:
        HTTPException: Si no se encuentran archivos o hay errores
        
    Example:
        ```bash
        GET /api/v1/download/Plantas/latest
        ```
    """
    try:
        print(f"⬇️ Solicitando descarga del archivo más reciente para: {category}")
        
        # Obtener el archivo CSV más reciente
        latest_file = get_latest_csv(category)
        
        if not latest_file or not os.path.exists(latest_file):
            raise HTTPException(
                status_code=404, 
                detail=f"No se encontraron archivos CSV en la categoría {category.value}"
            )
        
        # Obtener información del archivo
        file_info = get_file_info(latest_file)
        
        print(f"✅ Archivo encontrado: {file_info['filename']}")
        print(f"📊 Tamaño: {file_info['size_mb']} MB")
        print(f"📅 Última modificación: {file_info['last_modified_readable']}")
        print(f"📈 Registros: {file_info['row_count']}")
        
        # Configurar headers para descarga
        headers = {
            "Content-Disposition": f"attachment; filename={file_info['filename']}",
            "Content-Type": "text/csv",
            "X-File-Info": f"Size: {file_info['size_mb']}MB, Records: {file_info['row_count']}, Modified: {file_info['last_modified_readable']}"
        }
        
        return FileResponse(
            path=latest_file,
            filename=file_info['filename'],
            headers=headers
        )
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        raise HTTPException(status_code=500, detail=f"Error al procesar la solicitud: {str(e)}")

# ============================================================================
# ENDPOINTS DE BÚSQUEDA CON GEMINI (REEMPLAZAN ANALYZE)
# ============================================================================

@router.post(
    "/search/{category}",
    summary="🔍 BÚSQUEDA - Buscar en CSV usando Gemini AI",
    description="""
    ## 🔍 Endpoint de Búsqueda Inteligente con Gemini
    
    Este endpoint permite buscar información específica en los archivos CSV
    de biodiversidad usando la inteligencia artificial de Google Gemini.
    
    ### 🚀 Cómo Funciona:
    
    1. **📁 Lectura CSV**: Lee el archivo CSV más reciente de la categoría
    2. **🤖 Envío a Gemini**: Envía el CSV + query a la API de Gemini
    3. **🔍 Búsqueda IA**: Gemini busca y analiza la información solicitada
    4. **📤 Respuesta**: Retorna la respuesta estructurada de Gemini
    
    ### 🎯 Categorías Disponibles:
    
    - **Plantas**: Buscar en flora de Galápagos
    - **Animales**: Buscar en fauna de Galápagos
    - **Hongos**: Buscar en hongos de Galápagos
    - **Grupos_Ecologicos**: Buscar en grupos ecológicos
    
    ### 📊 Ejemplos de Búsqueda:
    
    - **"leon"** → Busca especies con "leon" en el nombre
    - **"cactus"** → Busca plantas tipo cactus
    - **"endemica"** → Busca especies endémicas
    - **"VU"** → Busca especies vulnerables (IUCN)
    
    ### 🌐 URLs de Ejemplo:
    
    - **Plantas**: `POST /api/v1/search/Plantas?query=cactus`
    - **Animales**: `POST /api/v1/search/Animales?query=leon`
    - **Hongos**: `POST /api/v1/search/Hongos?query=agaricus`
    - **Grupos**: `POST /api/v1/search/Grupos_Ecologicos?query=humeda`
    
    ### ⚠️ IMPORTANTE:
    
    - **Reemplaza** los endpoints de análisis antiguos
    - **Requiere** API Key de Gemini configurada
    - **Búsqueda inteligente** en lugar de datos hardcodeados
    """,
    tags=["search"],
    responses={
        200: {
            "description": "✅ Búsqueda completada exitosamente",
            "content": {
                "application/json": {
                    "example": {
                        "status": "success",
                        "query": "leon",
                        "category": "Animales",
                        "gemini_response": {
                            "query": "leon",
                            "category": "Animales",
                            "found": True,
                            "results": [
                                {
                                    "nombre_cientifico": "Zalophus wollebaeki",
                                    "nombre_comun_espanol": "Lobo Marino de Galápagos",
                                    "nombre_comun_ingles": "Galápagos Sea Lion",
                                    "familia": "Otariidae",
                                    "estado_iucn": "EN",
                                    "distribucion": "Todas las islas principales",
                                    "comentarios": "Mamífero marino endémico de Galápagos"
                                }
                            ],
                            "total_encontrados": 1,
                            "resumen": "Se encontró 1 especie relacionada con 'leon'"
                        }
                    }
                }
            }
        },
        404: {
            "description": "❌ No se encontraron archivos CSV para la categoría",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "No se encontraron archivos CSV en la categoría Plantas"
                    }
                }
            }
        },
        502: {
            "description": "❌ Error en la API de Gemini",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Error en API de Gemini: 400 - Invalid API key"
                    }
                }
            }
        }
    }
)
async def search_in_category(
    category: Category,
    query: str = Query(..., description="🔍 Término de búsqueda", example="leon")
):
    """
    🔍 Busca información en un CSV usando Gemini AI
    
    Este endpoint reemplaza los endpoints de análisis antiguos,
    proporcionando búsqueda inteligente en lugar de datos hardcodeados.
    
    Args:
        category: Categoría de biodiversidad
        query: Término de búsqueda del usuario
        
    Returns:
        Respuesta estructurada de Gemini con los resultados de búsqueda
        
    Raises:
        HTTPException: Si no se encuentran archivos o hay errores
        
    Example:
        ```bash
        POST /api/v1/search/Animales?query=leon
        ```
    """
    try:
        print(f"🔍 Búsqueda en {category.value} con query: '{query}'")
        
        # Importar el analizador CSV
        try:
            from data_scrapper.csv_analyzer import get_csv_analyzer
            csv_analyzer = get_csv_analyzer()
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"❌ Error de configuración del analizador CSV: {e}"
            )
        
        # El analizador CSV maneja automáticamente la lectura de archivos
        # No necesitamos leer manualmente el CSV aquí
        
        # Usar analizador CSV para búsqueda directa
        print("🔍 Realizando búsqueda con analizador CSV nativo...")
        result = csv_analyzer.search_species(
            category=category.value,
            query=query
        )
        
        print(f"✅ Búsqueda completada: {result.get('status', 'unknown')}")
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Error inesperado en búsqueda: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error interno en la búsqueda: {str(e)}"
        )

def _hardcoded_to_csv(data: List[BiodiversityData], category: Category) -> str:
    """
    Convierte datos hardcodeados a formato CSV para enviar a Gemini
    
    Args:
        data: Lista de datos hardcodeados
        category: Categoría de biodiversidad
        
    Returns:
        String en formato CSV
    """
    if not data:
        return "No hay datos disponibles"
    
    # Crear headers basados en el primer elemento
    first_item = data[0]
    headers = list(first_item.__dict__.keys())
    
    # Construir CSV
    csv_lines = [','.join(headers)]
    
    for item in data:
        row = []
        for header in headers:
            value = getattr(item, header, '')
            # Escapar comas y comillas
            if ',' in str(value) or '"' in str(value):
                value = f'"{str(value).replace('"', '""')}"'
            row.append(str(value))
        csv_lines.append(','.join(row))
    
    return '\n'.join(csv_lines)

# ============================================================================
# ENDPOINTS ESPECÍFICOS DE BÚSQUEDA PARA CADA CATEGORÍA
# ============================================================================

@router.post(
    "/search/plantas",
    summary="🌿 BÚSQUEDA - Buscar en Plantas con Gemini",
    description="Endpoint directo para buscar en datos de plantas de Galápagos usando Gemini AI",
    tags=["search"],
    include_in_schema=True
)
async def search_plantas(query: str = Query(..., description="🔍 Término de búsqueda", example="cactus")):
    """Endpoint directo para búsqueda en plantas con Gemini"""
    return await search_in_category(Category.Plantas, query)

@router.post(
    "/search/animales",
    summary="🦎 BÚSQUEDA - Buscar en Animales con Gemini",
    description="Endpoint directo para buscar en datos de animales de Galápagos usando Gemini AI",
    tags=["search"],
    include_in_schema=True
)
async def search_animales(query: str = Query(..., description="🔍 Término de búsqueda", example="leon")):
    """Endpoint directo para búsqueda en animales con Gemini"""
    return await search_in_category(Category.Animales, query)

@router.post(
    "/search/hongos",
    summary="🍄 BÚSQUEDA - Buscar en Hongos con Gemini",
    description="Endpoint directo para buscar en datos de hongos de Galápagos usando Gemini AI",
    tags=["search"],
    include_in_schema=True
)
async def search_hongos(query: str = Query(..., description="🔍 Término de búsqueda", example="agaricus")):
    """Endpoint directo para búsqueda en hongos con Gemini"""
    return await search_in_category(Category.Hongos, query)

@router.post(
    "/search/grupos",
    summary="🌍 BÚSQUEDA - Buscar en Grupos Ecológicos con Gemini",
    description="Endpoint directo para buscar en datos de grupos ecológicos de Galápagos usando Gemini AI",
    tags=["search"],
    include_in_schema=True
)
async def search_grupos(query: str = Query(..., description="🔍 Término de búsqueda", example="humeda")):
    """Endpoint directo para búsqueda en grupos ecológicos con Gemini"""
    return await search_in_category(Category.Grupos, query)

# ============================================================================
# ENDPOINT DE ESTADO DE LA API
# ============================================================================

@router.get(
    "/",
    summary="🏥 Estado de la API",
    description="""
    ##
    Este endpoint permite verificar el estado y salud de la API de scraping
    de biodiversidad de Galápagos.
    
    ### 📊 Información Proporcionada:
    
    - **Estado**: Indica si la API está funcionando correctamente
    - **Mensaje**: Descripción del estado actual
    - **Timestamp**: Momento de la verificación
    - **Versión**: Versión actual de la API
    - **Endpoints**: Lista de todos los endpoints disponibles
    
    ### 🔍 Casos de Uso:
    
    - **Monitoreo**: Verificar que la API esté activa
    - **Health Checks**: Integración con sistemas de monitoreo
    - **Debugging**: Confirmar que el servidor esté respondiendo
    - **Load Balancers**: Para balanceadores de carga
    
    ### ✅ Respuesta Esperada:
    
    ```json
    {
        "status": "healthy",
        "message": "API de Scraping de Biodiversidad de Galápagos funcionando correctamente",
        "timestamp": "2024-01-27T22:30:00Z",
        "version": "2.0.0",
        "endpoints": {
            "scraping": "/api/v1/scrape (POST)",
            "scraping_plantas": "/api/v1/scrape/plantas (POST)",
            "scraping_animales": "/api/v1/scrape/animales (POST)",
            "scraping_hongos": "/api/v1/scrape/hongos (POST)",
            "scraping_grupos": "/api/v1/scrape/grupos (POST)",
            "search": "/api/v1/search/{category} (POST)",
            "search_plantas": "/api/v1/search/plantas (POST)",
            "search_animales": "/api/v1/search/animales (POST)",
            "search_hongos": "/api/v1/search/hongos (POST)",
            "search_grupos": "/api/v1/search/grupos (POST)",
            "download": "/api/v1/download/{category}/latest (GET)",
            "status": "/api/v1/ (GET)",
            "docs": "/docs",
            "redoc": "/redoc"
        },
        "workflow": {
            "step1": "POST /scrape/{category} - Genera CSV",
            "step2": "POST /search/{category}?query=... - Búsqueda inteligente con Gemini",
            "step3": "GET /download/{category}/latest - Descarga CSV"
        }
    }
    ```
    """,
    tags=["status"],
    responses={
        200: {
            "description": "✅ API funcionando correctamente",
            "content": {
                "application/json": {
                    "example": {
                        "status": "healthy",
                        "message": "🌱 API de Scraping de Biodiversidad de Galápagos funcionando correctamente",
                        "timestamp": "2024-01-27T22:30:00Z",
                        "version": "2.0.0"
                    }
                }
            }
        }
    }
)
async def health_check():
    """
    🏥 Verifica el estado de salud de la API
    
    Returns:
        Diccionario con el estado actual de la API
        
    Example:
        ```bash
        GET /api/v1/
        ```
    """
    return {
        "status": "healthy", 
        "message": "🌱 API de Scraping de Biodiversidad de Galápagos funcionando correctamente",
        "timestamp": datetime.now().isoformat(),
        "version": "2.0.0",
        "endpoints": {
            "scraping": "/api/v1/scrape (POST)",
            "search": "/api/v1/search/{category} (POST)",
            "download": "/api/v1/download/{category}/latest (GET)",
            "status": "/api/v1/ (GET)",
            "docs": "/docs",
            "redoc": "/redoc"
        },
        "workflow": {
            "step1": "POST /scrape/{category} - Genera CSV",
            "step2": "POST /search/{category}?query=... - Búsqueda inteligente con Gemini",
            "step3": "GET /download/{category}/latest - Descarga CSV"
        }
    }

print("✅ Router creado exitosamente!")
print(f"🔗 Endpoints disponibles:")
print(f"   📊 Scraping: /scrape (POST), /scrape/plantas, /scrape/animales, /scrape/hongos, /scrape/grupos")
print(f"   📊 Análisis: /analyze (GET), /analyze/plantas, /analyze/animales, /analyze/hongos, /analyze/grupos")
print(f"   📥 Descarga: /download (GET), / (GET)")