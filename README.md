# Proyecto ETL de reclamos y solicitudes - INDECOPI

Este proyecto simula un proceso ETL para el tratamiento inicial de registros recibidos por una entidad pública.

## Archivos principales
- reclamos_indecopi_fuente.xlsx
- data_read.py
- data_transform.py
- data_export.py
- Jenkinsfile

## Flujo
1. READ: lectura y validación del archivo fuente.
2. TRANSFORM: limpieza, normalización, detección de duplicados y asignación preliminar.
3. EXPORT: generación del archivo final con hojas de detalle, duplicados y resúmenes.

## Salida
En la carpeta output se generan:
- 01_lectura_reclamos.xlsx
- 02_reclamos_transformados.xlsx
- 03_reporte_reclamos_indecopi.xlsx
