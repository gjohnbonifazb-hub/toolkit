#!/usr/bin/env python3
"""
Genera una Guía del Examen en DOCX con formato profesional.
Contenido: indicaciones del profesor, temario, plantilla de respuestas, checklist.

Uso:
    python gen_exam_guide.py --output guia.docx --subject "Asignatura"
"""

import argparse, os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn


def set_cell_shading(cell, color):
    shading = cell._element.get_or_add_tcPr()
    elm = shading.makeelement(qn('w:shd'), {
        qn('w:val'): 'clear', qn('w:color'): 'auto', qn('w:fill'): color
    })
    shading.append(elm)


def create_header_row(table, headers, color='003366'):
    hdr = table.rows[0]
    for j, h in enumerate(headers):
        cell = hdr.cells[j]
        cell.text = h
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                r.font.size = Pt(9)
        set_cell_shading(cell, color)


def build_guide(output_path, subject, master_name):
    doc = Document()
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)

    # Title
    title = doc.add_heading(f'Guía del Examen — {subject}', level=0)
    for run in title.runs:
        run.font.color.rgb = RGBColor(0, 0x33, 0x66)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(master_name)
    r.italic = True
    r.font.size = Pt(10)

    doc.add_page_break()

    # Section 1: Profe quotes
    doc.add_heading('Lo Que Dijo el Profesor Sobre el Examen', level=1)

    doc.add_heading('Formato y Estructura', level=2)
    items = [
        'Formato: Tipo test (MCQ)',
        'Contenido: Todos los temas del curso',
        'Las preguntas evalúan teoría y práctica',
    ]
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

    doc.add_heading('Recomendaciones del Profesor', level=2)
    quotes = [
        'Repasad los conceptos clave de cada tema',
        'Leed bien el enunciado antes de responder',
        'Practicad con ejercicios y ejemplos de clase',
    ]
    for q in quotes:
        p = doc.add_paragraph(style='List Bullet')
        r = p.add_run(f'\u00ab{q}\u00bb')
        r.italic = True

    doc.add_page_break()

    # Section 2: Checklist
    doc.add_heading('Checklist de Conceptos Críticos', level=1)
    doc.add_paragraph('Marca con \u2713 cada concepto cuando lo domines. Repasa antes del examen.')

    chk_headers = ['#', 'Concepto', '\u2713']
    concepts = [
        'Diferencia entre transformación y acción en Spark',
        'Pipeline de MLlib completo',
        'Arquitectura HDFS: NameNode vs DataNode',
        'Particiones y offsets en Kafka',
        'Tablas externas vs internas en Hive',
    ]

    table = doc.add_table(rows=1 + len(concepts), cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    create_header_row(table, chk_headers)

    for i, c in enumerate(concepts):
        row = table.rows[i + 1]
        for j, val in enumerate([str(i + 1), c, '']):
            cell = row.cells[j]
            cell.text = val
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j != 1 else WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs:
                    r.font.size = Pt(10)

    # Footer
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Generado con python-docx')
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

    doc.save(output_path)
    size = os.path.getsize(output_path)
    print(f'OK: {output_path} ({size} bytes)')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generar guía de examen DOCX')
    parser.add_argument('--output', required=True, help='Ruta del archivo DOCX de salida')
    parser.add_argument('--subject', default='Asignatura', help='Nombre de la asignatura')
    parser.add_argument('--master', default='Máster Universitario', help='Nombre del programa')
    args = parser.parse_args()
    build_guide(args.output, args.subject, args.master)
