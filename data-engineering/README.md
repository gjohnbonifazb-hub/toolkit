# Data Engineering

Pipelines de datos masivos, ETL, modelado y consultas analíticas. Trabajo realizado en el contexto del Máster en Análisis de Datos Masivos e IA (UNIR) y en entornos productivos.

## Proyectos

### TFM: Pipeline de Datos Masivos con MongoDB
- Ingesta de ~480K registros desde fuentes heterogéneas
- Modelado documental, índices, agregaciones
- PySpark para procesamiento distribuido
- Power BI / R para visualización

### Automatización de Reportes Telconet
- Monitoreo de red: extracción de métricas OTDR, detección de pérdidas
- Consolidación de datos de incidencias (1500+ tickets/mes)
- Reportes automáticos con python-docx

### Análisis de datos abiertos
- Procesamiento de datasets Eurostat, INEC
- Limpieza y transformación con pandas
- Exportación a formatos analíticos

## Stack
- **Base de datos:** MongoDB, MySQL
- **Procesamiento:** pandas, PySpark, R (ggplot2)
- **Automatización:** Python scripts, PowerShell
- **Visualización:** Power BI, R

## Cómo usar
```powershell
python etl_pipeline.py --input datos.csv --output mongo
```
