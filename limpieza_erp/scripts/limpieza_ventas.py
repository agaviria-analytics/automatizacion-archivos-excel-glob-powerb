# 📦 Importar librerías base
import glob
import pandas as pd
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
from funciones.tabla_estructurada import convertir_a_tabla_estructurada

# 🔧 Importar funciones de limpieza personalizadas
from funciones.fechas import convertir_fecha
from funciones.numeros import convertir_a_numero
from funciones.texto import limpiar_texto

# -----------------------------------------
# 📁 Buscar archivos Excel de ventas
# -----------------------------------------
archivos = glob.glob("../datos_sap/*.xlsx")
dataframes = []
columnas_esperadas = ['fecha', 'cliente', 'producto', 'valor']

# -----------------------------------------
# 🧼 Limpieza y validación de cada archivo
# -----------------------------------------
# Definir carpeta que contiene los archivos de ventas
carpeta_datos = 'datos_sap'
archivos = os.listdir(carpeta_datos)

dataframes = []
for archivo in archivos:
    ruta = os.path.join(carpeta_datos, archivo)
    df = pd.read_excel(ruta)

    # ✅ Uniformizar nombres de columnas a minúsculas y sin espacios
    df.columns = df.columns.str.strip().str.lower()

    # Verificar si las columnas coinciden con las esperadas
    columnas_esperadas = ['fecha', 'cliente', 'producto', 'valor']
    if not all(col in df.columns for col in columnas_esperadas):
        print(f"❌ Columnas faltantes o desordenadas en: {os.path.basename(archivo)} → {df.columns.tolist()}")
        continue  # Saltar archivo no válido

    # ✅ Aplicar funciones de limpieza
    df['fecha'] = df['fecha'].apply(convertir_fecha)
    df['cliente'] = df['cliente'].apply(limpiar_texto)
    df['producto'] = df['producto'].apply(limpiar_texto)
    df['valor'] = df['valor'].apply(convertir_a_numero)

    # Agregar columna con el nombre del archivo de origen
    df['archivo_origen'] = os.path.basename(archivo)

    # Agregar a la lista de dataframes limpios
    dataframes.append(df)

# -----------------------------------------
# 💾 Exportar archivo consolidado de ventas
# -----------------------------------------
if not dataframes:
    print("❌ No se encontraron archivos válidos para concatenar.")
    exit()

df_ventas = pd.concat(dataframes, ignore_index=True)
os.makedirs("archivo_limpio", exist_ok=True)
df_ventas.to_excel("archivo_limpio/ventas_limpias.xlsx", index=False)

# Convertir a tabla estructurada
convertir_a_tabla_estructurada("archivo_limpio/ventas_limpias.xlsx", "TablaVentas")
print("✅ Archivo 'ventas_limpias.xlsx' generado correctamente.")

# -----------------------------------------
# 🧼 Limpieza de archivo de CLIENTES
# -----------------------------------------
df_clientes = pd.read_excel("dimensiones/clientes.xlsx")
df_clientes.columns = df_clientes.columns.str.strip().str.lower()
df_clientes["cliente"] = df_clientes["cliente"].apply(limpiar_texto)
df_clientes["ciudad"] = df_clientes["ciudad"].apply(limpiar_texto)

df_clientes.to_excel("archivo_limpio/clientes_limpios.xlsx", index=False)
convertir_a_tabla_estructurada("archivo_limpio/clientes_limpios.xlsx", "TablaClientes")

# -----------------------------------------
# 🧼 Limpieza de archivo de PRODUCTOS
# -----------------------------------------
df_productos = pd.read_excel("dimensiones/productos.xlsx")
df_productos.columns = df_productos.columns.str.strip().str.lower()
df_productos["producto"] = df_productos["producto"].apply(limpiar_texto)
df_productos["categoria"] = df_productos["categoria"].apply(limpiar_texto)

df_productos.to_excel("archivo_limpio/productos_limpios.xlsx", index=False)
convertir_a_tabla_estructurada("archivo_limpio/productos_limpios.xlsx", "TablaProductos")

# -----------------------------------------
# ✅ Final
# -----------------------------------------
print("✅ Dimensiones limpias exportadas correctamente.")



