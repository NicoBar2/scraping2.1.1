import pandas as pd
import chardet


def detect_encoding(file_path):
    """Detecta automáticamente el encoding de un archivo."""
    with open(file_path, 'rb') as file:
        raw_data = file.read()
        result = chardet.detect(raw_data)
        return result['encoding']


def read_csv_with_fallback(filepath):
    """Intenta leer un CSV con múltiples encodings."""
    # Lista de encodings comunes a probar en orden
    encodings_to_try = [
        'utf-8',
        'latin-1',
        'iso-8859-1', 
        'cp1252',
        'utf-16',
        'ascii'
    ]
    
    # Primero intenta detectar automáticamente
    try:
        detected_encoding = detect_encoding(filepath)
        if detected_encoding and detected_encoding not in encodings_to_try:
            encodings_to_try.insert(0, detected_encoding)
    except:
        pass
    
    # Intenta cada encoding
    for encoding in encodings_to_try:
        try:
            df = pd.read_csv(
                filepath,  
                encoding=encoding
            ) 
            return df
        except UnicodeDecodeError:
            continue
        except Exception as e:
            continue
    return None
