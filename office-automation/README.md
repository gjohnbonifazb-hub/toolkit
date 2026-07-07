# Office Automation

Generación programática de documentos Word, Excel y PowerPoint usando Python. Elimina el trabajo manual repetitivo de creación de informes, guías y presentaciones.

## Componentes

### DOCX (`python-docx`)
- Documentos con formato profesional: tablas, encabezados, listas, colores
- Guías de estudio, exámenes, memorandos, plantillas
- Integración con datos externos (JSON, MongoDB, CSV)
- **Método primario:** `docx-generator` MCP + python-docx 1.2.0

### XLSX (`Win32COM`)
- Datos con fórmulas, formato condicional, gráficos
- Reportes de red, consolidación de tickets
- Integración directa con Excel vía COM

### PPTX (`Win32COM`)
- Diapositivas desde JSON/CSV
- Presentaciones de resultados, dashboards
- Automatización de informes semanales

## Stack
- **Primario:** python-docx 1.2.0 (vía docx-generator MCP)
- **Fallback:** Win32COM (formato extremo)
- **No usar:** docx-js (npm) — genera archivos corruptos en Word

## Cómo usar
```powershell
# Generar guía de examen
python gen_exam_guide.py --output guia.docx

# Generar reporte de red
python word_com.py --data reporte.json --template red.dotx
```
