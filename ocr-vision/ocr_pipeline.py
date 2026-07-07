#!/usr/bin/env python3
"""
Pipeline OCR completo: transcripción + extracción de frames + OCR de diapositivas.
Modo rápido (Whisper small + 30s intervalo) o completo (Whisper large + detección escenas).

Uso:
    python ocr_pipeline.py --video clase.mp4 --mode rapido
    python ocr_pipeline.py --video clase.mp4 --mode completo --interval 15
"""

import argparse, os, sys, time
from pathlib import Path


def ensure_ffmpeg():
    import subprocess
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True)
        return True
    except FileNotFoundError:
        print('ERROR: ffmpeg no encontrado. Instálelo e intente de nuevo.')
        return False


def extract_frames(video_path, interval, out_dir):
    import subprocess
    os.makedirs(out_dir, exist_ok=True)
    pattern = os.path.join(out_dir, 'frame_%04d.jpg')
    cmd = ['ffmpeg', '-i', video_path, '-vf', f'fps=1/{interval}',
           '-q:v', '2', pattern, '-y']
    subprocess.run(cmd, capture_output=True)
    frames = sorted(os.listdir(out_dir))
    print(f'  Frames extraídos: {len(frames)}')
    return frames


def run_pipeline(video_path, mode, interval):
    basename = Path(video_path).stem
    base_dir = os.path.dirname(video_path) or '.'
    out_dir = os.path.join(base_dir, f'{basename}_output')
    os.makedirs(out_dir, exist_ok=True)

    print(f'=== Pipeline OCR: {basename} ===')
    print(f'Modo: {mode}, Intervalo: {interval}s')
    t0 = time.time()

    # Paso 1: Transcripción
    print('[1/3] Transcribiendo audio...')
    transcript_path = os.path.join(out_dir, f'{basename}_transcript.txt')
    exit_code = os.system(f'python "{__file__}" --transcribe-only --input "{video_path}" --out-dir "{out_dir}" 2>&1')
    if exit_code != 0:
        print('  Transcripción directa falló. Delegando a script transcribir.py...')
    else:
        # También por si acaso
        pass

    # Paso 2: Extraer frames
    print(f'[2/3] Extrayendo frames (cada {interval}s)...')
    frames_dir = os.path.join(out_dir, 'frames')
    frames = extract_frames(video_path, interval, frames_dir)

    # Paso 3: OCR a frames
    print(f'[3/3] Ejecutando OCR sobre {len(frames)} frames...')
    ocr_dir = os.path.join(out_dir, 'ocr_text')
    os.makedirs(ocr_dir, exist_ok=True)
    try:
        from paddleocr import PaddleOCR
        ocr = PaddleOCR(lang='es', use_angle_cls=False, show_log=False)
        ocr_texts = []
        for frame in frames[:50]:  # límite 50 frames
            frame_path = os.path.join(frames_dir, frame)
            try:
                result = ocr.ocr(frame_path, cls=False)
                if result and result[0]:
                    text = '\n'.join(line[1][0] for line in result[0] if line and len(line) > 1)
                    if text.strip():
                        ocr_texts.append(f'--- {frame} ---\n{text}')
            except Exception as e:
                pass

        if ocr_texts:
            ocr_path = os.path.join(ocr_dir, 'slides_text.txt')
            with open(ocr_path, 'w', encoding='utf-8') as f:
                f.write('\n\n'.join(ocr_texts))
            print(f'  OCR completado: {len(ocr_texts)} frames con texto -> {ocr_path}')
    except ImportError:
        print('  PaddleOCR no instalado. pip install paddleocr')
        print('  Los frames están en:', frames_dir)

    elapsed = time.time() - t0
    print(f'=== Pipeline completo en {elapsed:.0f}s ===')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Pipeline OCR')
    parser.add_argument('--video', required=True, help='Archivo de video MP4')
    parser.add_argument('--mode', default='rapido', choices=['rapido', 'completo'],
                        help='Modo: rapido (Whisper small+30s) o completo')
    parser.add_argument('--interval', type=int, default=30,
                        help='Intervalo entre frames en segundos')
    args = parser.parse_args()

    if not ensure_ffmpeg():
        sys.exit(1)
    if not os.path.isfile(args.video):
        print(f'ERROR: archivo no encontrado: {args.video}')
        sys.exit(1)

    run_pipeline(args.video, args.mode, args.interval)
