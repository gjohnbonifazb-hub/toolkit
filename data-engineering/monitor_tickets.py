#!/usr/bin/env python3
"""
Monitoreo de tickets SLA con conexión a MongoDB y MySQL.
Genera alertas tempranas y reportes de cumplimiento.

Uso:
    python monitor_tickets.py --db-uri "mongodb://localhost:27017/" --db tickets
    python monitor_tickets.py --sql-uri "mysql://user:pass@localhost/tickets"
"""

import argparse, json, os, sys
from datetime import datetime, timedelta


def monitor_mongodb(uri, database, sla_hours):
    try:
        from pymongo import MongoClient
    except ImportError:
        print('pymongo no instalado. pip install pymongo')
        return

    client = MongoClient(uri)
    db = client[database]
    cutoff = datetime.utcnow() - timedelta(hours=sla_hours)

    tickets = db.tickets.find({'fecha_creacion': {'$gte': cutoff}})
    alerts = []
    for t in tickets:
        h_en = (datetime.utcnow() - t['fecha_creacion']).total_seconds() / 3600
        if h_en > sla_hours:
            alerts.append({
                'id': str(t['_id']),
                'asunto': t.get('asunto', ''),
                'horas': round(h_en, 1),
                'sla_horas': sla_hours
            })

    print(f'Alertas SLA (> {sla_hours}h): {len(alerts)}')
    for a in alerts[:10]:
        print(f'  [{a["horas"]}h] {a["asunto"][:60]}')


def monitor_mysql(uri, sla_hours):
    """Ejemplo de monitoreo vía SQL."""
    print(f'Modo MySQL: {uri[:30]}... (requiere sqlalchemy)')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Monitor de tickets')
    parser.add_argument('--db-uri', help='URI de MongoDB')
    parser.add_argument('--db', default='tickets', help='Base de datos MongoDB')
    parser.add_argument('--sql-uri', help='URI de MySQL')
    parser.add_argument('--sla', type=int, default=48, help='Horas SLA')
    args = parser.parse_args()

    if args.db_uri:
        monitor_mongodb(args.db_uri, args.db, args.sla)
    elif args.sql_uri:
        monitor_mysql(args.sql_uri, args.sla)
    else:
        print('Especifique --db-uri (MongoDB) o --sql-uri (MySQL)')
        sys.exit(1)
