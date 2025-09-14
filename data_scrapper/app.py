from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from data_scrapper.router.router import router
from data_scrapper.config import Config

print("🏗️ Creando aplicación FastAPI con ANALIZADOR CSV INTELIGENTE...")

app = FastAPI(
    title=Config.API_TITLE,
    description=Config.API_DESCRIPTION,
    version=Config.API_VERSION
)

# Configuración de CORS para permitir conexiones desde cualquier origen
print("🔒 Configurando CORS...")
app.add_middleware(
    CORSMiddleware,
    allow_origins=Config.CORS_ORIGINS,
    allow_credentials=Config.CORS_CREDENTIALS,
    allow_methods=Config.CORS_METHODS,
    allow_headers=Config.CORS_HEADERS,
)

print("🔗 Incluyendo router en la app...")
app.include_router(router, prefix="/api/v1")

print("✅ Aplicación FastAPI creada exitosamente!")
print(f"📋 Título: {app.title}")
print(f"📝 Descripción: {app.description[:100]}...")
print(f"🔢 Versión: {app.version}")
print(f"🌐 Endpoints: /api/v1/scrape (POST), /api/v1/search (POST), /api/v1/download (GET), /api/v1/")
print(f"📚 Documentación: /docs, /redoc, /redoc-custom")
print(f"🏷️ Tags: scraping, search, download, status")

# Endpoint personalizado para ReDoc con tema blanco
@app.get("/redoc-custom", include_in_schema=False)
async def custom_redoc():
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>🌱 API de Biodiversidad de Galápagos - Documentación</title>
        <meta charset="utf-8"/>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link href="https://fonts.googleapis.com/css?family=Montserrat:300,400,700|Roboto:300,400,700" rel="stylesheet">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Roboto', sans-serif;
                line-height: 1.6;
                color: #333;
                background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
                min-height: 100vh;
            }
            
            .header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-align: center;
                padding: 3rem 2rem;
                box-shadow: 0 4px 20px rgba(0,0,0,0.1);
            }
            
            .header h1 {
                font-family: 'Montserrat', sans-serif;
                font-size: 2.5rem;
                margin-bottom: 1rem;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            }
            
            .header p {
                font-size: 1.2rem;
                opacity: 0.9;
            }
            
            .container {
                max-width: 1200px;
                margin: 0 auto;
                padding: 2rem;
            }
            
            .info-cards {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 2rem;
                margin-bottom: 3rem;
            }
            
            .info-card {
                background: white;
                padding: 2rem;
                border-radius: 15px;
                box-shadow: 0 8px 25px rgba(0,0,0,0.1);
                border-left: 5px solid #667eea;
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            
            .info-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 35px rgba(0,0,0,0.15);
            }
            
            .info-card h3 {
                color: #667eea;
                margin-bottom: 1rem;
                font-size: 1.3rem;
            }
            
            .endpoints {
                background: white;
                padding: 2rem;
                border-radius: 15px;
                box-shadow: 0 8px 25px rgba(0,0,0,0.1);
                margin-bottom: 2rem;
            }
            
            .endpoints h3 {
                color: #667eea;
                margin-bottom: 1.5rem;
                font-size: 1.5rem;
                text-align: center;
            }
            
            .endpoint-item {
                background: #f8f9fa;
                padding: 1.5rem;
                margin-bottom: 1rem;
                border-radius: 10px;
                border-left: 4px solid #667eea;
                transition: all 0.3s ease;
            }
            
            .endpoint-item:hover {
                background: #e9ecef;
                transform: translateX(5px);
            }
            
            .endpoint-item strong {
                color: #495057;
                font-size: 1.1rem;
                display: block;
                margin-bottom: 0.5rem;
            }
            
            .category-tag {
                display: inline-block;
                padding: 0.3rem 0.8rem;
                border-radius: 20px;
                font-size: 0.8rem;
                font-weight: bold;
                margin-bottom: 0.5rem;
                color: white;
            }
            
            .tag-status { background: linear-gradient(135deg, #28a745, #20c997); }
            .tag-scraping { background: linear-gradient(135deg, #007bff, #6610f2); }
            .tag-download { background: linear-gradient(135deg, #fd7e14, #e83e8c); }
            .tag-convert { background: linear-gradient(135deg, #6f42c1, #e83e8c); }
            
            .description {
                color: #6c757d;
                margin-bottom: 0.5rem;
                font-style: italic;
            }
            
            .url {
                background: #e9ecef;
                padding: 0.5rem;
                border-radius: 5px;
                font-family: 'Courier New', monospace;
                font-size: 0.9rem;
                color: #495057;
                border: 1px solid #dee2e6;
            }
            
            .redoc-link {
                display: inline-block;
                padding: 1rem 2rem;
                margin: 0.5rem;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-decoration: none;
                border-radius: 25px;
                font-weight: bold;
                transition: all 0.3s ease;
                box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            }
            
            .redoc-link:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 20px rgba(0,0,0,0.3);
                color: white;
            }
            
            .footer {
                background: #343a40;
                color: white;
                text-align: center;
                padding: 2rem;
                margin-top: 3rem;
            }
            
            .footer a {
                color: #667eea;
                text-decoration: none;
            }
            
            .footer a:hover {
                text-decoration: underline;
            }
            
            .stats-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 1rem;
                margin-top: 1rem;
            }
            
            .stat-item {
                text-align: center;
                padding: 1rem;
                background: #f8f9fa;
                border-radius: 10px;
            }
            
            .stat-number {
                font-size: 1.5rem;
                font-weight: bold;
                color: #667eea;
            }
            
            .stat-label {
                color: #6c757d;
                font-size: 0.9rem;
            }
            
            .usage-examples {
                background: #f8f9fa;
                padding: 1rem;
                border-radius: 8px;
                margin-top: 1rem;
                border-left: 3px solid #28a745;
            }
            
            .usage-examples h4 {
                color: #28a745;
                margin-bottom: 0.5rem;
                font-size: 1rem;
            }
            
            .usage-examples code {
                background: #e9ecef;
                padding: 0.2rem 0.4rem;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
                font-size: 0.85rem;
            }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🌱 API de Biodiversidad de Galápagos con ANALIZADOR CSV INTELIGENTE</h1>
            <p>Documentación Interactiva y Personalizada - Búsqueda Ultra-Rápida</p>
        </div>
        
        <div class="container">
            <div class="info-cards">
                <div class="info-card">
                    <h3>🌿 Categorías Disponibles</h3>
                    <p>Plantas, Animales, Hongos y Grupos Ecológicos de las Islas Galápagos</p>
                    <div class="stats-grid">
                        <div class="stat-item">
                            <div class="stat-number">4</div>
                            <div class="stat-label">Categorías</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">100K+</div>
                            <div class="stat-label">Registros</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">⚡</div>
                            <div class="stat-label">CSV Nativo</div>
                        </div>
                    </div>
                </div>
                
                <div class="info-card">
                    <h3>🚀 Funcionalidades</h3>
                    <p>Scraping automático, búsqueda ultra-rápida con analizador CSV nativo, descarga de archivos y validación de datos</p>
                    <div class="stats-grid">
                        <div class="stat-item">
                            <div class="stat-number">3</div>
                            <div class="stat-label">Tipos de Endpoints</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">8</div>
                            <div class="stat-label">Endpoints Totales</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">⚡</div>
                            <div class="stat-label">Ultra-Rápido</div>
                        </div>
                    </div>
                </div>
                
                <div class="info-card">
                    <h3>📊 Datos Proporcionados</h3>
                    <p>Información taxonómica, distribución geográfica, estado de conservación, nombres comunes y búsqueda ultra-rápida nativa</p>
                    <div class="stats-grid">
                        <div class="stat-item">
                            <div class="stat-number">20+</div>
                            <div class="stat-label">Campos por Registro</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">15</div>
                            <div class="stat-label">Islas Cubiertas</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">🔍</div>
                            <div class="stat-label">Búsqueda CSV</div>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="endpoints">
                <h3>🚀 Endpoints Disponibles</h3>
                
                <div class="endpoint-item">
                    <strong>GET /api/v1/</strong>
                    <span class="category-tag tag-status">Status</span>
                    <div class="description">Verificar estado de la API y listar todos los endpoints disponibles</div>
                    <div class="url">http://localhost:8001/api/v1/</div>
                </div>
                
                            <div class="endpoint-item">
                <strong>POST /api/v1/scrape?category={categoria}</strong>
                <span class="category-tag tag-scraping">Scraping</span>
                <div class="description">Extraer datos de biodiversidad por categoría (hace scraping y guarda CSV)</div>
                <div class="url">http://localhost:8001/api/v1/scrape?category=Plantas</div>
                <div class="usage-examples">
                    <h4>📋 Ejemplos de Uso:</h4>
                    <p><strong>Plantas:</strong> <code>?category=Plantas</code></p>
                    <p><strong>Animales:</strong> <code>?category=Animales</code></p>
                    <p><strong>Hongos:</strong> <code>?category=Hongos</code></p>
                    <p><strong>Grupos Ecológicos:</strong> <code>?category=Grupos_Ecologicos</code></p>
                </div>
            </div>
                
                <div class="endpoint-item">
                    <strong>POST /api/v1/scrape/plantas</strong>
                    <span class="category-tag tag-scraping">Scraping</span>
                    <div class="description">Endpoint directo para extraer y guardar datos de plantas de Galápagos en CSV</div>
                    <div class="url">http://localhost:8001/api/v1/scrape/plantas</div>
                    <div class="usage-examples">
                        <h4>📁 Archivo Generado:</h4>
                        <p><code>Plantas/Plantas_combined.csv</code> (107,974+ registros)</p>
                    </div>
                </div>
                
                <div class="endpoint-item">
                    <strong>POST /api/v1/scrape/animales</strong>
                    <span class="category-tag tag-scraping">Scraping</span>
                    <div class="description">Endpoint directo para extraer y guardar datos de animales de Galápagos en CSV</div>
                    <div class="url">http://localhost:8001/api/v1/scrape/animales</div>
                    <div class="usage-examples">
                        <h4>📁 Archivo Generado:</h4>
                        <p><code>Animales/Animales_combined.csv</code> (100,000+ registros)</p>
                    </div>
                </div>
                
                <div class="endpoint-item">
                    <strong>POST /api/v1/scrape/hongos</strong>
                    <span class="category-tag tag-scraping">Scraping</span>
                    <div class="description">Endpoint directo para extraer y guardar datos de hongos de Galápagos en CSV</div>
                    <div class="url">http://localhost:8001/api/v1/scrape/hongos</div>
                    <div class="usage-examples">
                        <h4>📁 Archivo Generado:</h4>
                        <p><code>Hongos/Hongos_combined.csv</code> (50,000+ registros)</p>
                    </div>
                </div>
                
                <div class="endpoint-item">
                    <strong>POST /api/v1/scrape/grupos</strong>
                    <span class="category-tag tag-scraping">Scraping</span>
                    <div class="description">Endpoint directo para extraer y guardar datos de grupos ecológicos de Galápagos en CSV</div>
                    <div class="url">http://localhost:8001/api/v1/scrape/grupos</div>
                    <div class="usage-examples">
                        <h4>📁 Archivo Generado:</h4>
                        <p><code>Grupos_Ecologicos/Grupos_Ecologicos_combined.csv</code></p>
                    </div>
                </div>
                
                                <div class="endpoint-item">
                <strong>POST /api/v1/search/{categoria}?query=...</strong>
                <span class="category-tag tag-convert">🔍 SEARCH</span>
                <div class="description">Búsqueda ultra-rápida en CSV usando analizador nativo - Reemplaza los endpoints de análisis</div>
                <div class="url">http://localhost:8001/api/v1/search/Plantas?query=cactus</div>
                <div class="usage-examples">
                    <h4>📋 Ejemplos de Uso:</h4>
                    <p><strong>Plantas:</strong> <code>/search/Plantas?query=cactus</code></p>
                    <p><strong>Animales:</strong> <code>/search/Animales?query=leon</code></p>
                    <p><strong>Hongos:</strong> <code>/search/Hongos?query=agaricus</code></p>
                    <p><strong>Grupos Ecológicos:</strong> <code>/search/Grupos_Ecologicos?query=humeda</code></p>
                    <h4>⚡ Características:</h4>
                    <p>Búsqueda instantánea nativa, respuestas precisas, análisis completo del CSV</p>
                </div>
            </div>
                
                <div class="endpoint-item">
                    <strong>GET /api/v1/download/{categoria}/latest</strong>
                    <span class="category-tag tag-download">📥 DOWNLOAD</span>
                    <div class="description">Descargar el archivo CSV más reciente de una categoría (sin hacer scraping)</div>
                    <div class="url">http://localhost:8001/api/v1/download/Plantas/latest</div>
                    <div class="usage-examples">
                        <h4>📋 Ejemplos de Uso:</h4>
                        <p><strong>Plantas:</strong> <code>/download/Plantas/latest</code></p>
                        <p><strong>Animales:</strong> <code>/download/Animales/latest</code></p>
                        <p><strong>Hongos:</strong> <code>/download/Hongos/latest</code></p>
                        <p><strong>Grupos Ecológicos:</strong> <code>/download/Grupos_Ecologicos/latest</code></p>
                    </div>
                </div>
            </div>
            
            <div class="endpoints">
                <h3>🔄 Flujo de Trabajo Recomendado</h3>
                
                <div class="endpoint-item">
                    <strong>1️⃣ Generar Datos CSV</strong>
                    <span class="category-tag tag-scraping">PASO 1</span>
                    <div class="description">Usar endpoints POST /scrape para extraer datos y guardarlos en CSV</div>
                    <div class="url">POST /api/v1/scrape/plantas</div>
                </div>
                
                <div class="endpoint-item">
                    <strong>2️⃣ Búsqueda Ultra-Rápida con CSV Nativo</strong>
                    <span class="category-tag tag-convert">PASO 2</span>
                    <div class="description">Usar POST /search para búsqueda instantánea y respuestas precisas</div>
                    <div class="url">POST /api/v1/search/Plantas?query=cactus</div>
                </div>
                
                <div class="endpoint-item">
                    <strong>3️⃣ Descargar Archivos CSV</strong>
                    <span class="category-tag tag-download">PASO 3</span>
                    <div class="description">Usar GET /download para descargar el archivo CSV más reciente</div>
                    <div class="url">GET /api/v1/download/Plantas/latest</div>
                </div>
            </div>
            
            <div style="text-align: center;">
                <a href="/redoc" class="redoc-link">📖 Ver Documentación Técnica Completa</a>
                <br>
                <a href="/docs" class="redoc-link" style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);">🔧 Probar Endpoints Interactivamente</a>
            </div>
        </div>
        
        <div class="footer">
            <p>🌱 Desarrollado para la conservación de la biodiversidad de Galápagos</p>
            <p>⚡ Potenciado con analizador CSV nativo para búsquedas ultra-rápidas</p>
            <p>📚 Datos proporcionados por la <a href="https://datazone.darwinfoundation.org/" style="color: #667eea;">Fundación Darwin</a></p>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)