import uvicorn
from data_scrapper.app import app
from data_scrapper.config import Config

print("🚀 Iniciando aplicación de scraping con ANALIZADOR CSV NATIVO...")
print("📁 Directorio actual:", __file__)
print("🔧 Importando app desde:", app)

# Validar configuración del analizador CSV
print("\n🔍 Validando configuración del analizador CSV...")
try:
    from data_scrapper.csv_analyzer import CSVAnalyzer
    test_analyzer = CSVAnalyzer()
    print("✅ Analizador CSV configurado correctamente")
    print("⚡ Búsquedas ultra-rápidas habilitadas")
except Exception as e:
    print(f"⚠️ Analizador CSV no disponible: {e}")
    print("💡 Verifica que pandas esté instalado")

# Mostrar configuración
print("\n🔧 Configuración de la API:")
Config.print_config()

if __name__ == "__main__":
    print("\n🎯 Ejecutando servidor uvicorn...")
    print(f"🌐 Host: {Config.HOST}")
    print(f"🚪 Puerto: {Config.PORT}")
    print("🔄 Modo reload: False")
    
    try:
        uvicorn.run(
            app,  # Usar la app importada directamente
            host=Config.HOST,
            port=Config.PORT,
            reload=False  # Desactivar reload para evitar problemas
        )
    except Exception as e:
        print(f"❌ Error al ejecutar servidor: {e}")
        import traceback
        traceback.print_exc()