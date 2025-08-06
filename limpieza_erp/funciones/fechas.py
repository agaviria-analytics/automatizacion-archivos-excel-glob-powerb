import pandas as pd
import re

def convertir_fecha(valor):
    try:
        if isinstance(valor, (int, float)):
            return pd.to_datetime('1899-12-30') + pd.to_timedelta(valor, unit='D')
        elif isinstance(valor, str):
            valor = re.sub(r"[^\d/]", "", valor.strip())
            return pd.to_datetime(valor, dayfirst=True, errors='coerce')
        elif isinstance(valor, pd.Timestamp):  # 🟢 Nuevo bloque agregado
            return valor
        else:
            return pd.to_datetime(valor, errors='coerce')
    except:
        return pd.NaT
