import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "output" / "02_reclamos_transformados.xlsx"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "03_reporte_reclamos_indecopi.xlsx"

print("EXPORT OK - Inicio de exportación")

df = pd.read_excel(INPUT_FILE)

duplicados = df[df["ES_DUPLICADO"] == True].copy()
resumen_area = df.groupby("AREA_PRELIMINAR").size().reset_index(name="TOTAL")
resumen_tipo = df.groupby(df["TIPO_SOLICITUD"].fillna("Sin categoría")).size().reset_index(name="TOTAL")

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Detalle", index=False)
    duplicados.to_excel(writer, sheet_name="Duplicados", index=False)
    resumen_area.to_excel(writer, sheet_name="Resumen_Area", index=False)
    resumen_tipo.to_excel(writer, sheet_name="Resumen_Tipo", index=False)

print(f"Archivo final generado: {OUTPUT_FILE.name}")
print("EXPORT OK - Proceso de exportación finalizado")
