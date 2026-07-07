# Study Materials Pipeline

Pipeline completo que transforma transcripciones de clase, PDFs y videos en tres materiales de estudio listos para usar. Diseñado para el programa de Maestría UNIR.

## Input
- Transcripciones de clase (.txt, .md)
- PDFs de PowerPoint, artículos, guías
- Videos MP4 de sesiones grabadas

## Output (3 materiales)

### 📘 Guía de Estudio
- Resumen completo con tablas, ejemplos de código, priorización
- Formato Markdown para Obsidian / navegación personal
- Temas priorizados por frecuencia en examen

### 🎯 Simulacro Interactivo
- HTML auto-contenido (cero dependencias externas)
- Timer de 60 min, scoring automático, retroalimentación
- Sidebar temática, diseño responsive (#003366)
- 30 preguntas tipo MCQ (formato UNIR)

### 📝 Guía del Examen
- "Lo que dijo el profe" — citas textuales de sesiones de repaso
- Plantilla de respuestas imprimible paso a paso
- Checklist de conceptos críticos
- Formato DOCX profesional con python-docx

## Pipeline
```
PDFs + Videos → Extracción → Análisis → 3 Materiales → Entrega
   (pypdf)    (OCR +     (formato    (Guía.md +   (Obsidian +
              Whisper)    examen,     Simulacro    carpeta
                         temario)    .html +      curso)
                                     Guía.docx)
```

## Stack
- **Extracción:** pypdf 6.12.2, faster-whisper, PaddleOCR
- **Análisis:** DeepSeek / Gemini para clasificación de contenido
- **Generación:** python-docx (DOCX), HTML/CSS/JS nativo (simulacro)
- **Entrega:** Obsidian vault, OneDrive

## Tiempo estimado
~20 minutos de principio a fin (vs. 4-6 horas manual).
