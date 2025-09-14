#!/usr/bin/env python3
"""
Script de prueba para el analizador CSV nativo
"""

import sys
import os

# Agregar el directorio del proyecto al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_scrapper.csv_analyzer import CSVAnalyzer

def test_csv_analyzer():
    """Prueba el analizador CSV"""
    print("🧪 PROBANDO ANALIZADOR CSV NATIVO")
    print("=" * 50)
    
    try:
        # Crear instancia del analizador
        analyzer = CSVAnalyzer()
        print("✅ Analizador CSV creado exitosamente")
        
        # Probar búsqueda en Animales
        print("\n🔍 Probando búsqueda en Animales...")
        result = analyzer.search_species("Animales", "rana")
        
        print(f"✅ Búsqueda exitosa:")
        print(f"   - Query: {result['query']}")
        print(f"   - Categoría: {result['category']}")
        print(f"   - Encontrados: {result['found']}")
        print(f"   - Total resultados: {result['total_encontrados']}")
        print(f"   - Método: {result['metodo']}")
        print(f"   - Tiempo: {result['tiempo_estimado']}")
        
        if result['results']:
            print(f"\n📋 Primeros resultados:")
            for i, item in enumerate(result['results'][:3]):
                print(f"   {i+1}. {item.get('nombre_cientifico', 'N/A')} - {item.get('nombre_comun', 'N/A')}")
        
        # Probar información del CSV
        print(f"\n📊 Información del CSV de Animales:")
        csv_info = analyzer.get_csv_info("Animales")
        for key, value in csv_info.items():
            print(f"   - {key}: {value}")
            
    except Exception as e:
        print(f"❌ Error en la prueba: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_csv_analyzer()
