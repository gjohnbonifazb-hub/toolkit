#!/usr/bin/env python3
"""
Extrae texto de archivos PDF usando pypdf.
Soporta archivo único o carpeta completa.

Uso:
    python extract_pdfs.py --input documento.pdf --out-dir ./txt/
    python extract_pdfs.py --input-dir ./pdfs/ --out-dir ./txt/
"""

import argparse, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
try:
    from pypdf import PdfReader
    HAS_PYPDF = True
except ImportError:
    HAS_PYPDF = False


def extract_text_pypdf(path):
    reader = PdfReader(path)
    text = []
    for page in reader.pages:
        t = page.extract_text()
        if t:
            text.append(t)
    return '\n'.join(text)


def process_file(pdf_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    basename = os.path.splitext(os.path.basename(pdf_path))[0]
    out_path = os.path.join(out_dir, f'{basename}.txt')

    print(f'Procesando: {pdf_path}...', end=' ')
    try:
        if HAS_PYPDF:
            text = extract_text_pypdf(pdf_path)
        else:
            raise ImportError('pypdf no instalado. Ejecute: pip install pypdf')

        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f'OK ({len(text)} caracteres) -> {out_path}')
    except Exception as e:
        print(f'ERROR: {e}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Extraer texto de PDFs')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--input', help='Archivo PDF individual')
    group.add_argument('--input-dir', help='Directorio con PDFs')
    parser.add_argument('--out-dir', default='./pdf_extracts', help='Directorio de salida')

    args = parser.parse_args()

    if args.input:
        process_file(args.input, args.out_dir)
    elif args.input_dir:
        for f in sorted(os.listdir(args.input_dir)):
            if f.lower().endswith('.pdf'):
                process_file(os.path.join(args.input_dir, f), args.out_dir)
