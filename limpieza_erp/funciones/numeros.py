import pandas as pd

def convertir_a_numero(x):
    try:
        x = str(x)
        x = x.replace('.', '')
        x = x.replace(',', '.')
        return pd.to_numeric(x, errors='coerce')
    except:
        return None
