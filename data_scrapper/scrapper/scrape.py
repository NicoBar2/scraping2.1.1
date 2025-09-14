from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
import pandas as pd

from data_scrapper.scrapper.impl.scrape_links import scrape_links
from data_scrapper.scrapper.impl.fetch import process_links_with_pandas
from data_scrapper.enums import Category

def scrap(category: Category = Category.Animales) -> pd.DataFrame:
    """
    Realiza scraping de datos de biodiversidad para una categoría específica
    
    Args:
        category: Categoría de biodiversidad a scrapear
        
    Returns:
        DataFrame de pandas con los datos extraídos
    """
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Usar webdriver-manager para manejar ChromeDriver automáticamente
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    try:
        links, category_name = scrape_links(driver, category)
        combinatedata = process_links_with_pandas(links)

        # Crear la carpeta de la categoría si no existe
        # Usar el mapeo correcto de carpetas
        folder_mapping = {
            Category.Plantas: "Plantas",
            Category.Animales: "Animales", 
            Category.Hongos: "Hongos",
            Category.Grupos: "Grupos_Ecologicos"
        }
        category_folder = folder_mapping.get(category, category_name)
        os.makedirs(category_folder, exist_ok=True)
        
        # Guardar el archivo en la carpeta de la categoría
        output_path = os.path.join(category_folder, f"{category.value}_combined.csv")
        combinatedata.to_csv(output_path, index=False)
        
        print(f"💾 Archivo guardado en: {output_path}")

        return combinatedata
    finally:
        driver.quit()


if __name__ == "__main__":
    category = Category.Hongos
    scrap(category)
