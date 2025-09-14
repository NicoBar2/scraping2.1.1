import pandas as pd
import csv
import os
import glob
import unicodedata
from typing import List, Dict, Any
from fastapi import HTTPException
from datetime import datetime

class CSVAnalyzer:
    """
    Analizador CSV nativo para búsqueda rápida y eficiente de especies
    Busca automáticamente el archivo más reciente en cada categoría
    Búsqueda inteligente que ignora tildes, mayúsculas y minúsculas
    """
    
    def __init__(self):
        self.cache = {}  # Cache para archivos ya leídos
        self.file_paths = {}  # Cache para rutas de archivos más recientes
        print("🔧 Analizador CSV inteligente inicializado - Búsquedas instantáneas")
        print("📁 Buscará automáticamente el archivo más reciente en cada categoría")
        print("🔍 Búsqueda inteligente: ignora tildes, mayúsculas y minúsculas")
    
    def _normalize_text(self, text: str) -> str:
        """
        Normaliza texto removiendo tildes y convirtiendo a minúsculas
        
        Args:
            text: Texto a normalizar
            
        Returns:
            Texto normalizado sin tildes y en minúsculas
        """
        if not text or pd.isna(text):
            return ""
        
        # Convertir a string si no lo es
        text = str(text)
        
        # Remover tildes (á -> a, é -> e, ñ -> n, etc.)
        normalized = unicodedata.normalize('NFD', text)
        normalized = ''.join(c for c in normalized if not unicodedata.combining(c))
        
        # Convertir a minúsculas
        return normalized.lower().strip()
    
    def _find_latest_csv(self, category: str) -> str:
        """
        Encuentra el archivo CSV más reciente en la carpeta de la categoría
        
        Args:
            category: Categoría de biodiversidad
            
        Returns:
            Ruta del archivo CSV más reciente
            
        Raises:
            FileNotFoundError: Si no hay archivos CSV en la categoría
        """
        if category in self.file_paths:
            return self.file_paths[category]
        
        # Buscar todos los archivos CSV en la carpeta de la categoría
        category_path = f"{category}/"
        if not os.path.exists(category_path):
            raise FileNotFoundError(f"Carpeta de categoría no encontrada: {category_path}")
        
        # Buscar archivos CSV con diferentes patrones
        csv_patterns = [
            f"{category_path}*.csv",
            f"{category_path}*{category}*.csv",
            f"{category_path}*combined*.csv",
            f"{category_path}*merged*.csv"
        ]
        
        all_csv_files = []
        for pattern in csv_patterns:
            all_csv_files.extend(glob.glob(pattern))
        
        if not all_csv_files:
            raise FileNotFoundError(f"No se encontraron archivos CSV en {category_path}")
        
        # Encontrar el archivo más reciente por fecha de modificación
        latest_file = max(all_csv_files, key=os.path.getmtime)
        latest_time = os.path.getmtime(latest_file)
        
        # Formatear fecha para mostrar
        latest_date = datetime.fromtimestamp(latest_time).strftime('%Y-%m-%d %H:%M:%S')
        
        print(f"📁 Categoría '{category}':")
        print(f"   🔍 Archivos encontrados: {len(all_csv_files)}")
        print(f"   📅 Archivo más reciente: {os.path.basename(latest_file)}")
        print(f"   🕒 Última modificación: {latest_date}")
        
        # Guardar en cache
        self.file_paths[category] = latest_file
        
        return latest_file
    
    def search_species(self, category: str, query: str) -> Dict[str, Any]:
        """
        Búsqueda directa y eficiente en CSV con normalización inteligente
        
        Args:
            category: Categoría de biodiversidad
            query: Término de búsqueda
            
        Returns:
            Resultados estructurados de la búsqueda en formato híbrido
        """
        try:
            print(f"🔍 Buscando '{query}' en categoría '{category}'...")
            print(f"🔤 Normalizando búsqueda: '{query}' -> '{self._normalize_text(query)}'")
            
            # Leer CSV con pandas (muy rápido) - usa archivo más reciente
            df = self._get_dataframe(category)
            
            # Búsqueda inteligente en múltiples columnas con normalización
            results = self._search_in_dataframe(df, query)
            
            print(f"✅ Búsqueda completada: {len(results)} resultados encontrados")
            
            # Formato híbrido recomendado: técnico + user-friendly
            return {
                "status": "success",
                "query": query,
                "query_normalizada": self._normalize_text(query),
                "category": category,
                "found": len(results) > 0,
                "total_encontrados": len(results),
                "archivo_analizado": os.path.basename(self.file_paths.get(category, "N/A")),
                
                "resultados": results,
                
                "resumen": {
                    "búsqueda_completada": True,
                    "total_registros_archivo": len(df),
                    "tiempo_procesamiento": "instantáneo",
                    "metodo": "CSV nativo (pandas) - búsqueda inteligente",
                    "archivo_usado": os.path.basename(self.file_paths.get(category, "N/A")),
                    "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    "caracteristicas_busqueda": [
                        "Ignora tildes y acentos",
                        "Ignora mayúsculas y minúsculas",
                        "Búsqueda en múltiples columnas",
                        "Cache inteligente para archivos"
                    ]
                }
            }
            
        except Exception as e:
            print(f"❌ Error en análisis CSV: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Error en análisis CSV: {str(e)}")
    
    def _get_dataframe(self, category: str) -> pd.DataFrame:
        """
        Lee CSV y lo convierte a DataFrame con cache
        Usa el archivo más reciente automáticamente
        
        Args:
            category: Categoría de biodiversidad
            
        Returns:
            DataFrame de pandas con los datos
        """
        if category not in self.cache:
            # Encontrar el archivo CSV más reciente
            file_path = self._find_latest_csv(category)
            
            print(f"📖 Leyendo archivo más reciente: {os.path.basename(file_path)}")
            df = pd.read_csv(file_path, low_memory=False)
            
            # Limpiar datos
            df = df.fillna('')
            print(f"📊 CSV cargado: {len(df)} registros, {len(df.columns)} columnas")
            
            self.cache[category] = df
            
        return self.cache[category]
    
    def _search_in_dataframe(self, df: pd.DataFrame, query: str) -> List[Dict[str, Any]]:
        """
        Búsqueda inteligente en múltiples columnas con normalización
        
        Args:
            df: DataFrame de pandas
            query: Término de búsqueda
            
        Returns:
            Lista de resultados encontrados
        """
        # Normalizar la consulta del usuario
        query_normalized = self._normalize_text(query)
        
        # Columnas relevantes para búsqueda (prioridad alta)
        search_columns = [
            'English Common Name', 'Spanish Common Name', 'Local Name',
            'Genus', 'Specific Epithtet', 'Family', 'Order', 'Class'
        ]
        
        # Filtrar columnas que existen en el DataFrame
        existing_columns = [col for col in search_columns if col in df.columns]
        print(f"🔍 Buscando en columnas: {existing_columns}")
        print(f"🎯 Búsqueda normalizada: '{query}' -> '{query_normalized}'")
        
        # Crear máscara de búsqueda con normalización
        mask = df[existing_columns].astype(str).apply(
            lambda x: x.apply(self._normalize_text).str.contains(query_normalized, na=False, regex=False)
        ).any(axis=1)
        
        # Obtener resultados
        results_df = df[mask]
        print(f"🎯 Registros que coinciden con '{query}' (normalizado: '{query_normalized}'): {len(results_df)}")
        
        # Convertir a formato de respuesta
        results = []
        for idx, row in results_df.iterrows():
            try:
                result = {
                    "nombre_cientifico": f"{row.get('Genus', '')} {row.get('Specific Epithtet', '')}".strip(),
                    "nombre_comun": row.get('Spanish Common Name', row.get('English Common Name', '')),
                    "familia": row.get('Family', ''),
                    "orden": row.get('Order', ''),
                    "clase": row.get('Class', ''),
                    "reino": row.get('Kingdom', ''),
                    "filo": row.get('Phylum or Division', ''),
                    "estado_iucn": row.get('IUCN Status', ''),
                    "origen": row.get('Origin', ''),
                    "distribucion": self._get_distribution(row),
                    "comentarios": row.get('Spanish Comments', row.get('English Comments', '')),
                    "taxon_id": row.get('TaxonID', ''),
                    "comentarios_taxonomicos": row.get('Taxonomic Comments', '')
                }
                
                # Limpiar valores vacíos
                result = {k: v for k, v in result.items() if v and str(v).strip()}
                results.append(result)
                
            except Exception as e:
                print(f"⚠️ Error procesando fila {idx}: {str(e)}")
                continue
        
        return results
    
    def _get_distribution(self, row) -> str:
        """
        Extrae información de distribución de las columnas de islas
        
        Args:
            row: Fila del DataFrame
            
        Returns:
            String con las islas donde está presente la especie
        """
        island_columns = [
            'Darwin', 'Española', 'Fernandina', 'Floreana', 'Genovesa',
            'Isabela', 'Marchena', 'Pinta', 'Pinzón', 'San Cristóbal',
            'Santa Cruz', 'Santa Fé', 'Santiago', 'Wolf'
        ]
        
        present_islands = []
        for island in island_columns:
            if island in row and pd.notna(row[island]) and row[island] == True:
                present_islands.append(island)
        
        return ", ".join(present_islands) if present_islands else "No especificada"
    
    def get_csv_info(self, category: str) -> Dict[str, Any]:
        """
        Obtiene información general del CSV más reciente
        
        Args:
            category: Categoría de biodiversidad
            
        Returns:
            Información del archivo CSV
        """
        try:
            # Encontrar archivo más reciente
            latest_file = self._find_latest_csv(category)
            df = self._get_dataframe(category)
            
            return {
                "categoria": category,
                "archivo_actual": os.path.basename(latest_file),
                "ruta_completa": latest_file,
                "ultima_modificacion": datetime.fromtimestamp(os.path.getmtime(latest_file)).strftime('%Y-%m-%d %H:%M:%S'),
                "total_registros": len(df),
                "total_columnas": len(df.columns),
                "columnas_disponibles": list(df.columns),
                "tamaño_archivo": f"{os.path.getsize(latest_file) / (1024*1024):.2f} MB"
            }
            
        except Exception as e:
            return {"error": str(e)}
    
    def refresh_cache(self, category: str = None):
        """
        Refresca el cache para forzar la búsqueda de archivos más recientes
        
        Args:
            category: Categoría específica a refrescar, o None para todas
        """
        if category:
            if category in self.cache:
                del self.cache[category]
            if category in self.file_paths:
                del self.file_paths[category]
            print(f"🔄 Cache refrescado para categoría: {category}")
        else:
            self.cache.clear()
            self.file_paths.clear()
            print("🔄 Cache refrescado para todas las categorías")

# Instancia global del analizador
csv_analyzer: CSVAnalyzer = None

def get_csv_analyzer() -> CSVAnalyzer:
    """
    Obtiene o crea la instancia global del analizador CSV
    
    Returns:
        Instancia del analizador CSV
    """
    global csv_analyzer
    
    if csv_analyzer is None:
        csv_analyzer = CSVAnalyzer()
    
    return csv_analyzer
