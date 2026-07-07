#!/usr/bin/env python3
"""
Transcripción de video/audio con faster-whisper (GPU).
Fallback automático a API Gemini si Whisper falla.

Uso:
    python transcribir.py --input clase.mp4 --lang es --model small
    python transcribir.py --input-dir ./videos/ --lang en
"""

import argparse, json, os, sys, time
from pathlib import Path


def transcribe_whisper(path, model_size, lang):
    """Transcribe usando faster-whisper."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print('faster-whisper no instalado. pip install faster-whisper')
        return None

    model = WhisperModel(model_size, device='cuda', compute_type='float16')
    segments, info = model.transcribe(path, language=lang, beam_size=5)
    text = ' '.join(seg.text for seg in segments)
    return text.strip()


def transcribe_gemini_fallback(path, lang):
    """Fallback a Gemini API si Whisper falla."""
    try:
        import google.generativeai as genai
        api_key = os.environ.get('GEMINI_API_KEY')
        if not api_key:
            print('GEMINI_API_KEY no configurada. Saltando fallback.')
            return None
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash')
        audio = genai.upload_file(path)
        prompt = f"Transcribe este audio a texto en {lang}. Solo texto, sin comentarios."
        response = model.generate_content([prompt, audio])
        return response.text.strip()
    except Exception as e:
        print(f'Fallback Gemini falló: {e}')
        return None


def process_file(path, model_size, lang, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    basename = Path(path).stem
    out_path = os.path.join(out_dir, f'{basename}.txt')

    print(f'Transcribiendo: {path}...', end=' ')
    t0 = time.time()

    text = transcribe_whisper(path, model_size, lang)
    if not text:
        print('Whisper falló, intentando fallback Gemini...', end=' ')
        text = transcribe_gemini_fallback(path, lang)

    if text:
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(text)
        elapsed = time.time() - t0
        print(f'OK ({len(text)} chars, {elapsed:.0f}s) -> {out_path}')
    else:
        print('ERROR: no se pudo transcribir')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Transcripción video/audio')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--input', help='Archivo individual (mp4, mp3, wav, m4a)')
    group.add_argument('--input-dir', help='Directorio con archivos')
    parser.add_argument('--lang', default='es', help='Código de idioma (es, en, fr)')
    parser.add_argument('--model', default='small', help='Modelo Whisper (tiny, base, small, medium, large-v3)')
    parser.add_argument('--out-dir', default='./transcripts', help='Directorio de salida')

    args = parser.parse_args()

    if args.input:
        process_file(args.input, args.model, args.lang, args.out_dir)
    elif args.input_dir:
        exts = ('.mp4', '.mp3', '.wav', '.m4a', '.mov')
        for f in sorted(os.listdir(args.input_dir)):
            if f.lower().endswith(exts):
                process_file(os.path.join(args.input_dir, f), args.model, args.lang, args.out_dir)
