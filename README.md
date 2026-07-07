# 🧰 toolkit

> Pipelines, automatizaciones y herramientas que resuelven problemas reales.

Un repositorio que recoge el trabajo práctico de ingeniería de datos, automatización de procesos y construcción de agentes de IA. Nada de humo — solo código que corre en producción.

## 📦 Contenido

| Carpeta | Qué hay |
|---------|---------|
| [`data-engineering/`](data-engineering/) | ETL, MongoDB (~480K registros), pipelines batch, consultas analíticas |
| [`ocr-vision/`](ocr-vision/) | Transcripción de video (Whisper), OCR de diapositivas, extracción de frames con ffmpeg |
| [`office-automation/`](office-automation/) | Generación programática de DOCX, XLSX, PPTX con python-docx y Win32COM |
| [`study-materials/`](study-materials/) | Pipeline completo: PDF → análisis → simulacro interactivo HTML + guía DOCX |
| [`ai-agents/`](ai-agents/) | MCP servers, skills personalizados, orquestación multi-agente |
| [`monitoring/`](monitoring/) | Scripts de diagnóstico, health checks, automatización de reportes |
| [`scripts/`](scripts/) | Utilidades transversales: PDF extraction, verify, data conversion |

## 🛠 Stack

| Capa | Tecnologías |
|------|------------|
| Lenguajes | Python, PowerShell, SQL, R, Bash |
| Datos | MongoDB, MySQL, pandas, Spark (PySpark) |
| Visión/ASR | faster-whisper, ffmpeg, PaddleOCR, Gemini Vision API |
| Ofimática | python-docx, Win32COM (Word, Excel, PowerPoint) |
| Agentes IA | OpenCode, LangChain, MCP Protocol, Groq, DeepSeek, Gemini |
| Control | Git, GitHub CLI, GitHub Actions |

## 📈 Impacto

- **Tickets Telconet:** Automatizaciones que redujeron 1500+ tickets/mes de <48h a <15 min
- **TFM Maestría:** Pipeline de datos masivos con MongoDB (~480K registros) + Spark
- **Materiales estudio:** Pipeline OCR + transcripción → 3 materiales/semana (antes 0)
- **Agentes IA:** 8 MCP servers, 5 skills personalizados, orquestación multi-modelo

## 🚀 Cómo usar

Cada subdirectorio tiene su propio README con instrucciones. Los scripts están auto-contenidos — clone y ejecute:

```powershell
git clone https://github.com/gjohnbonifazb-hub/toolkit.git
cd toolkit/ocr-vision
python transcribir.py --help
```

## 📄 Licencia

MIT — use, modifique, comparta.
