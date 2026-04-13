import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "reclamos_indecopi_fuente.xlsx"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / "01_lectura_reclamos.xlsx"

REQUIRED_COLUMNS = [
    "ID_REGISTRO",
    "NOMBRES",
    "APELLIDOS",
    "EMAIL",
    "TIPO_SOLICITUD",
    "DESCRIPCION",
    "FECHA_REGISTRO",
    "CANAL",
]

print("READ OK - Inicio de lectura del archivo fuente")

df = pd.read_excel(INPUT_FILE)

missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
if missing:
    raise ValueError(f"Faltan columnas obligatorias: {missing}")

print(f"Columnas validadas correctamente: {', '.join(REQUIRED_COLUMNS)}")
print(f"Total de registros leídos: {len(df)}")

df.to_excel(OUTPUT_FILE, index=False)
print(f"Archivo generado: {OUTPUT_FILE.name}")
print("READ OK - Proceso de lectura finalizado")
