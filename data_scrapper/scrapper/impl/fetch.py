import pandas as pd
import requests
from io import StringIO
import os
from .clean import read_csv_with_fallback


def process_links_with_pandas(links):
    
    session = requests.Session()
    dataframes = []
    
    for link in links:
        url = link.get_attribute("href")
        
        try:
            with session.get(url, timeout=10) as response:
                response.raise_for_status()
                content = StringIO(response.text)
                df = read_csv_with_fallback(content)

                if df is not None:
                    dataframes.append(df)            #appends guarda a la lista de dataframes
                    
        except Exception as e:
            print(f"Error: {url}")
    
    # Combinar todos los DataFrames
    if dataframes:
        combined_df = pd.concat(dataframes, ignore_index=True)
        return combined_df
    else:
        return pd.DataFrame()

