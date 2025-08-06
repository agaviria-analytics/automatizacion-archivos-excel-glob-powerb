from unidecode import unidecode

import re

def limpiar_texto(x):
    if isinstance(x, str):
        x = x.strip().lower()
        x = unidecode(x)
        x = re.sub(r'\s{2,}', ' ', x)
    return x
