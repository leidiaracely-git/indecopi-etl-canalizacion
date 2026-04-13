import pandas as pd
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "output" / "01_lectura_reclamos.xlsx"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "02_reclamos_transformados.xlsx"

print("TRANSFORM OK - Inicio de transformación")

df = pd.read_excel(INPUT_FILE)

def clean_text(value):
    if pd.isna(value):
        return ""
    value = str(value).strip()
    value = re.sub(r"\s+", " ", value)
    return value

for col in ["NOMBRES", "APELLIDOS", "EMAIL", "TIPO_SOLICITUD", "DESCRIPCION", "CANAL"]:
    df[col] = df[col].apply(clean_text)

df["NOMBRES"] = df["NOMBRES"].str.title()
df["APELLIDOS"] = df["APELLIDOS"].str.title()
df["EMAIL"] = df["EMAIL"].str.lower()
df["TIPO_SOLICITUD"] = df["TIPO_SOLICITUD"].replace("", pd.NA)
df["DESCRIPCION"] = df["DESCRIPCION"].str.replace(r"\s+", " ", regex=True)

df["FECHA_REGISTRO"] = pd.to_datetime(df["FECHA_REGISTRO"], errors="coerce")

df["LLAVE_DUPLICADO"] = (
    df["NOMBRES"].fillna("") + "|" +
    df["APELLIDOS"].fillna("") + "|" +
    df["EMAIL"].fillna("") + "|" +
    df["DESCRIPCION"].fillna("")
)
df["ES_DUPLICADO"] = df.duplicated(subset=["LLAVE_DUPLICADO"], keep=False)

def sugerir_area(row):
    categoria = (row.get("TIPO_SOLICITUD") or "")
    descripcion = (row.get("DESCRIPCION") or "")
    texto = f"{categoria} {descripcion}".lower()

    if "barrera" in texto or "municipalidad" in texto or "requisito" in texto or "licencia" in texto:
        return "Comisión de Eliminación de Barreras Burocráticas"
    if "dumping" in texto or "subsidio" in texto or "importacion" in texto or "antidumping" in texto:
        return "Comisión de Dumping, Subsidios y Eliminación de Barreras Comerciales No Arancelarias"
    if "consumidor" in texto or "garantía" in texto or "garantia" in texto or "producto" in texto or "cobro" in texto:
        return "Protección al Consumidor"
    if "marca" in texto or "signo" in texto or "niza" in texto:
        return "Dirección de Signos Distintivos"
    if "obra" in texto or "autor" in texto or "copia no autorizada" in texto:
        return "Dirección de Derecho de Autor"
    return "Revisión Manual"

df["AREA_PRELIMINAR"] = df.apply(sugerir_area, axis=1)
df["ESTADO_PRELIMINAR"] = df["ES_DUPLICADO"].map({True:"Revisar duplicidad", False:"Listo para canalización inicial"})

print(f"Registros transformados: {len(df)}")
print(f"Duplicados detectados: {int(df['ES_DUPLICADO'].sum())}")

df.to_excel(OUTPUT_FILE, index=False)
print(f"Archivo generado: {OUTPUT_FILE.name}")
print("TRANSFORM OK - Proceso de transformación finalizado")
