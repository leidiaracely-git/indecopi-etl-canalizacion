# Proyecto ETL de reclamos y solicitudes - INDECOPI

Este proyecto simula un proceso ETL para el tratamiento inicial de registros recibidos por una entidad pública.

## Archivos principales

* reclamos\_indecopi\_fuente.xlsx
* data\_read.py
* data\_transform.py
* data\_export.py
* Jenkinsfile

## Flujo

1. READ: lectura y validación del archivo fuente.
2. TRANSFORM: limpieza, normalización, detección de duplicados y asignación preliminar.
3. EXPORT: generación del archivo final con hojas de detalle, duplicados y resúmenes.

## Salida

En la carpeta output se generan:

* 01\_lectura\_reclamos.xlsx
* 02\_reclamos\_transformados.xlsx
* 03\_reporte\_reclamos\_indecopi.xlsx

Proceso ETL orientado a la depuracion de registros, deteccion de duplicados probables y canalizacion preliminar de reclamos y solicitudes en INDECOPI.

