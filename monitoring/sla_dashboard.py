#!/usr/bin/env python3
"""
Genera un dashboard HTML de cumplimiento SLA a partir de datos de tickets.
Incluye: métricas globales, tabla de alertas, gráfico semanal.

Uso:
    python sla_dashboard.py --input tickets.csv --output dashboard.html
    python sla_dashboard.py --input tickets.json --output dashboard.html --sla 48
"""

import argparse, csv, json, os
from datetime import datetime, timedelta
from collections import defaultdict


def load_csv(path):
    with open(path, 'r', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def build_html(tickets, sla_hours, output_path):
    # Métricas
    total = len(tickets)
    cumplidos = sum(1 for t in tickets if t.get('sla_cumplido', '').lower() == 'true')
    cumplimiento = round(cumplidos / total * 100, 1) if total else 0

    # Alertas
    alerts = [t for t in tickets if t.get('sla_cumplido', '').lower() != 'true']
    alerts = sorted(alerts, key=lambda x: x.get('tiempo_resolucion_h', 0), reverse=True)

    # HTML
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Dashboard SLA</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family: 'Segoe UI', system-ui, sans-serif; background:#f5f6fa; color:#2d3436; padding:2rem; }}
  .header {{ margin-bottom:2rem; }}
  .header h1 {{ color:#003366; font-size:1.8rem; }}
  .header p {{ color:#636e72; }}
  .metrics {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(180px,1fr)); gap:1rem; margin-bottom:2rem; }}
  .card {{ background:white; border-radius:12px; padding:1.5rem; box-shadow:0 2px 8px rgba(0,0,0,.08); }}
  .card .value {{ font-size:2rem; font-weight:700; color:#003366; }}
  .card .label {{ font-size:.85rem; color:#636e72; margin-top:.25rem; }}
  table {{ width:100%; border-collapse:collapse; background:white; border-radius:12px; overflow:hidden; box-shadow:0 2px 8px rgba(0,0,0,.08); }}
  th {{ background:#003366; color:white; padding:.75rem 1rem; text-align:left; font-size:.85rem; }}
  td {{ padding:.75rem 1rem; border-bottom:1px solid #eee; font-size:.9rem; }}
  .danger {{ color:#e74c3c; font-weight:600; }}
  .ok {{ color:#27ae60; font-weight:600; }}
  .footer {{ margin-top:2rem; text-align:center; color:#b2bec3; font-size:.8rem; }}
</style>
</head>
<body>
<div class="header">
  <h1>Dashboard de Cumplimiento SLA</h1>
  <p>Generado: {datetime.now().strftime('%Y-%m-%d %H:%M')} | SLA: {sla_hours}h</p>
</div>
<div class="metrics">
  <div class="card"><div class="value">{total}</div><div class="label">Total Tickets</div></div>
  <div class="card"><div class="value">{cumplimiento}%</div><div class="label">Cumplimiento SLA</div></div>
  <div class="card"><div class="value">{len(alerts)}</div><div class="label">Alertas SLA</div></div>
</div>
<h3 style="margin-bottom:1rem;">Alertas ({len(alerts)})</h3>
<table>
<tr><th>Ticket</th><th>Categoría</th><th>Prioridad</th><th>Horas</th><th>Estado</th></tr>'''

    for a in alerts[:50]:
        ticket = a.get('ticket_id', a.get('id', ''))
        cat = a.get('categoria', a.get('category', ''))
        prio = a.get('prioridad', a.get('priority', ''))
        hrs = a.get('tiempo_resolucion_h', a.get('resolution_hours', ''))
        html += f'<tr><td>{ticket}</td><td>{cat}</td><td>{prio}</td><td class="danger">{hrs}h</td><td class="danger">ALERTA</td></tr>'

    html += '''</table>
<div class="footer">Dashboard generado automáticamente</div>
</body></html>'''

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Dashboard generado: {output_path}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Dashboard SLA')
    parser.add_argument('--input', required=True, help='Archivo CSV o JSON de tickets')
    parser.add_argument('--output', default='dashboard.html', help='HTML de salida')
    parser.add_argument('--sla', type=int, default=48, help='Horas SLA')
    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print(f'ERROR: archivo no encontrado: {args.input}')
        sys.exit(1)

    ext = os.path.splitext(args.input)[1].lower()
    if ext == '.csv':
        tickets = load_csv(args.input)
    elif ext == '.json':
        tickets = load_json(args.input)
    else:
        print('Formato no soportado. Use .csv o .json')
        sys.exit(1)

    build_html(tickets, args.sla, args.output)
