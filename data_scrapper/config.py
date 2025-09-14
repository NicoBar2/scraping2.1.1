import os
from typing import Optional

class Config:
    """
    Configuración centralizada de la aplicación
    """
    
    # API Configuration
    API_TITLE = "🌱 API de Biodiversidad de Galápagos con ANALIZADOR CSV INTELIGENTE"
    API_DESCRIPTION = "API de Scraping de Biodiversidad de Galápagos con Analizador CSV Nativo Ultra-Rápido"
    API_VERSION = "3.0.0"
    
    # Server Configuration
    HOST = "0.0.0.0"
    PORT = 8001
    
    # CORS Configuration
    CORS_ORIGINS = ["*"]
    CORS_CREDENTIALS = True
    CORS_METHODS = ["*"]
    CORS_HEADERS = ["*"]
    
    # Data Directory
    DATA_DIR = "data"
    
    # Categories
    CATEGORIES = {
        "Plantas": "Plantas",
        "Animales": "Animales", 
        "Hongos": "Hongos",
        "Grupos_Ecologicos": "Grupos_Ecologicos"
    }
    
    @classmethod
    def print_config(cls):
        """
        Imprime la configuración actual de la aplicación
        """
        print("\n🔧 CONFIGURACIÓN DE LA API:")
        print("=" * 50)
        print(f"   📝 Descripción: {cls.API_DESCRIPTION}")
        print(f"   🔢 Versión: {cls.API_VERSION}")
        print(f"   🌐 Host: {cls.HOST}")
        print(f"   🚪 Puerto: {cls.PORT}")
        print(f"   📁 Directorio de datos: {cls.DATA_DIR}")
        print(f"   🌿 Plantas: {cls.CATEGORIES['Plantas']}")
        print(f"   🦎 Animales: {cls.CATEGORIES['Animales']}")
        print(f"   🍄 Hongos: {cls.CATEGORIES['Hongos']}")
        print(f"   🌍 Grupos: {cls.CATEGORIES['Grupos_Ecologicos']}")
        print(f"   ⚡ Analizador: CSV Nativo Ultra-Rápido")
        print(f"   🔍 Búsqueda: Inteligente (sin tildes/mayúsculas)")
        print("=" * 50)
