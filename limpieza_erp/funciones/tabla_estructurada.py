from openpyxl import load_workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

def convertir_a_tabla_estructurada(ruta_archivo, nombre_tabla):
    wb = load_workbook(ruta_archivo)
    ws = wb.active

    max_fila = ws.max_row
    max_col = ws.max_column
    letra_final = get_column_letter(max_col)
    rango_tabla = f"A1:{letra_final}{max_fila}"

    tabla = Table(displayName=nombre_tabla, ref=rango_tabla)

    estilo = TableStyleInfo(name="TableStyleMedium9", showFirstColumn=False,
                            showLastColumn=False, showRowStripes=True, showColumnStripes=False)
    tabla.tableStyleInfo = estilo

    ws.add_table(tabla)
    wb.save(ruta_archivo)
