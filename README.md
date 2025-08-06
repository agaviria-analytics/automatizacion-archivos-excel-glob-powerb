
# 📁 Práctica: Automatización y Consolidación de Archivos con Python + Power BI

Este proyecto demuestra cómo automatizar la carga, limpieza y consolidación de archivos Excel mensuales utilizando **Python**, para luego analizarlos mediante un dashboard interactivo en **Power BI**.  
Está diseñado como una práctica empresarial real, ideal para portafolio de un Analista de Datos.

---

## 🚀 Objetivo del proyecto

Simular el procesamiento mensual de multiples archivos extraídos desde un ERP (como SAP), automatizando su limpieza y consolidación con Python.  
Posteriormente, el archivo unificado es analizado en Power BI mediante un modelo de datos optimizado con medidas DAX.

---

## 🧩 Estructura del proyecto

```
practica_automatizacion_archivos/
│
├── limpieza_erp/
│ ├── datos_sap/                    # Archivos sucios mensuales (enero, febrero, ...)
│ ├── dimensiones/                  # Archivos de clientes y productos
│ ├── archivo_limpio/               # Salida final con archivos listos para Power BI
│ ├── funciones/                    # Scripts modulares: texto, fechas, números, etc.
│ ├── scripts/                      # Script principal de limpieza
│ └── paquetes.txt                  # Librerías necesarias
│
├── dashboard.PNG # Imagen final del dashboard
└── README.md # Documentación del proyecto
```

---

## 🐍 Automatización en Python

### 📌 Librerías utilizadas:

- `pandas` → para cargar, limpiar y manipular los datos.
- `glob` → para detectar automáticamente todos los archivos `.xlsx` de una carpeta.
- `openpyxl` → para exportar el archivo consolidado.
- `os` → para manejar rutas dinámicas.
- `from unidecode import unidecode` → para estandarizar texto (eliminar tildes).
- `re` → para limpieza de texto con expresiones regulares.

Se recomienda activar un entorno virtual antes de ejecutar el proyecto.

### 🔄 Flujo del script `limpieza_archivos.py`

1. **Carga automática de todos los archivos en `/limpieza_erp/`** usando `glob`.
2. Limpieza y estandarización de columnas con funciones modulares:
   - `limpiar_texto()`
   - `convertir_fecha()`
   - `convertir_a_numero()`
3. Agregado de columna `archivo_origen` para trazabilidad.
4. Unión de todos los archivos en un solo DataFrame.
5. Exportación del resultado limpio a un único archivo `.xlsx` estructurado.

---

## ⚠️ Tips técnicos y buenas prácticas

### 📌 Sobre limpieza de texto:
- Se preservan los espacios entre nombres y apellidos (ej: `juan perez`).
- Se eliminan tildes y espacios innecesarios.
- Se convierte todo a minúsculas para evitar duplicados lógicos.

```python
def limpiar_texto(x):
    if isinstance(x, str):
        x = x.strip().lower()
        x = unidecode(x)
        x = re.sub(r"\s+", " ", x)
    return x
```

### 📌 Sobre `glob`:
- Permite **detectar automáticamente** todos los archivos `.xlsx` sin necesidad de codificar uno por uno.
- Ideal para flujos mensuales: si llega un nuevo archivo, solo se agrega a la carpeta y el script lo procesará automáticamente.

### 📌 Sobre exportación:
- El archivo final se guarda en tabla estructurada, listo para Power BI.
- Se usa `openpyxl` como motor de exportación:  
  `df.to_excel("ventas_limpias.xlsx", engine="openpyxl", index=False)`

---

🧠 Tips técnicos y Buenas prácticas
    glob.glob() permite procesar automáticamente todos los archivos nuevos del mes.
    Cada función está en su propio módulo para mayor reutilización.
    La limpieza se enfoca en generar tablas consistentes y trazables para Power BI.
    El campo archivo_origen ayuda a identificar el origen de cada registro.

## 📊 Análisis en Power BI

- Se creó un **modelo estrella** con las siguientes tablas:
  - `Ventas` (tabla de hechos)
  - `Clientes` (dimensión)
  - `Productos` (dimensión)
  - `TablaCalendario` (dimensión de fechas)

### 🔧 Medidas DAX incluidas:
- `Total Ventas`
- `Cantidad de Ventas`
- `Ticket Promedio`

### 📈 Visualizaciones:
- Ventas por mes
- Ventas por producto y ciudad
- Mapa de ventas geolocalizadas
- Filtros por cliente, producto y ciudad

---

## 📌 Buenas prácticas en Power BI

- Se usó una **tabla calendario personalizada** para evitar errores con fechas.
- El campo `Mes` fue ordenado por `MesNumero` para controlar el orden cronológico.
- Se aplicaron colores y formatos para destacar insights rápidamente.

---

## 📈 Resultado Final

A partir de los datos procesados, se generó el siguiente dashboard interactivo:

![Dashboard Ventas](dashboard.PNG)

---

## ✅ Conclusión

Este proyecto demuestra cómo automatizar la limpieza de datos mensuales y construir un modelo de análisis en Power BI paso a paso.  
Es una práctica completa que puede adaptarse a contextos reales como ventas, inventario, entregas o logística.



🔗 **Autor:** Héctor Alejandro Gaviria  
📅 Proyecto realizado en 2025 – Automatización y Análisis de Datos Empresariales
