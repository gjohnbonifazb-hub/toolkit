# OCR & Vision Pipeline

Pipeline completo de transcripción de video y OCR de diapositivas. Construido para procesar clases universitarias y generar materiales de estudio automáticamente.

## Componentes

### Transcription (`transcribir.py`)
- **faster-whisper** con modelo small/large-v3
- GPU acceleration via CUDA
- Fallback automático a Gemini API si Whisper falla
- Soporte multi-idioma (es, en, fr)
- Sin límite de tamaño de archivo

### Frame Extraction (`frames_extractor.py`)
- Extracción por intervalo (15s/30s) vs scene detection
- ffmpeg nativo, parámetros calibrados para clases grabadas
- Nombrado cronológico para reconstrucción

### OCR Pipeline (`video_lecture_ocr.py`)
- Transcripción + frames + OCR en un solo comando
- PaddleOCR para texto en diapositivas
- Gemini Vision API como backend alternativo
- Salida sincronizada: texto + timestamp + slide

### SOP de Referencia
`SOP_OCR_PIPELINE.md` — documento de operación estándar con:
- Parámetros calibrados (intervalo 15s, sensibilidad 0.3)
- Troubleshooting (ArrayMemoryError, scene detection ineficaz)
- Modos rápido (Whisper small + 30s) vs completo (large-v3 + scene detect)

## Stack
- **ASR:** faster-whisper (CUDA)
- **Visión:** ffmpeg, PaddleOCR, Gemini Vision API
- **Fallback IA:** Gemini 2.5 Flash (1M contexto)
- **Infra:** Python 3.11, Windows, GPU NVIDIA

## Cómo usar
```powershell
# Transcripción rápida
python transcribir.py --video clase.mp4 --model small

# Pipeline completo
python video_lecture_ocr.py --video clase.mp4 --modo rapido
```
