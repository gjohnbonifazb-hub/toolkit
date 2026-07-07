#!/usr/bin/env python3
"""
Valida la integridad de archivos DOCX.
Verifica: estructura ZIP, contenido XML mínimo, tamaño.

Uso:
    python validate_docx.py --file documento.docx
    python validate_docx.py --dir ./output/
"""

import argparse, os, zipfile


def validate_docx(path):
    errors = []
    info = {'path': path, 'size': os.path.getsize(path)}

    # 1. Es un ZIP válido?
    try:
        with zipfile.ZipFile(path, 'r') as z:
            names = z.namelist()
            info['entries'] = len(names)
            # Verificar contenido mínimo de un DOCX
            required = ['[Content_Types].xml', 'word/document.xml']
            for r in required:
                if r not in names:
                    errors.append(f'Falta entrada requerida: {r}')
    except zipfile.BadZipFile:
        errors.append('No es un archivo ZIP válido')
    except Exception as e:
        errors.append(f'Error al leer ZIP: {e}')

    info['valid'] = len(errors) == 0
    info['errors'] = errors
    return info


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Validar archivos DOCX')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--file', help='Archivo DOCX individual')
    group.add_argument('--dir', help='Directorio con DOCX')
    args = parser.parse_args()

    files = []
    if args.file:
        files = [args.file]
    elif args.dir:
        files = [os.path.join(args.dir, f) for f in os.listdir(args.dir) if f.endswith('.docx')]

    for f in sorted(files):
        info = validate_docx(f)
        status = 'OK' if info['valid'] else 'ERROR'
        print(f'[{status}] {f} ({info["size"]} bytes, {info.get("entries", "?")} entries)')
        for e in info.get('errors', []):
            print(f'       -> {e}')
