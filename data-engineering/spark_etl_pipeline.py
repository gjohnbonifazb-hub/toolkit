#!/usr/bin/env python3
"""
Pipeline ETL con PySpark: extracción, transformación y carga.
Incluye agregaciones, uniones, y escritura a Parquet.
Diseñado para procesamiento masivo de datos (1500+ tickets/mes).

Uso:
    spark-submit spark_etl_pipeline.py --input ./data/tickets.parquet --output ./analytics/
"""

import argparse
from pyspark.sql import SparkSession, functions as F
from pyspark.sql.types import *


def create_spark():
    return SparkSession.builder \
        .appName('ETL Pipeline') \
        .config('spark.sql.adaptive.enabled', 'true') \
        .config('spark.sql.adaptive.coalescePartitions.enabled', 'true') \
        .getOrCreate()


def run_etl(input_path, output_path):
    spark = create_spark()

    # Lectura
    print(f'Leyendo datos: {input_path}')
    df = spark.read.parquet(input_path)
    print(f'Registros: {df.count():,}')

    # Transformaciones
    print('Aplicando transformaciones...')
    transformed = df \
        .filter(F.col('fecha_cierre').isNotNull()) \
        .withColumn('tiempo_resolucion_h',
                    F.round(
                        (F.unix_timestamp('fecha_cierre') -
                         F.unix_timestamp('fecha_creacion')) / 3600, 2)) \
        .withColumn('sla_cumplido',
                    F.when(F.col('tiempo_resolucion_h') <= F.col('sla_horas'), True).otherwise(False))

    # Agregaciones
    print('Calculando métricas...')
    metrics = transformed.groupBy('categoria', 'prioridad').agg(
        F.count('*').alias('total'),
        F.avg('tiempo_resolucion_h').alias('tme_promedio_h'),
        F.sum(F.when(F.col('sla_cumplido'), 1).otherwise(0)).alias('sla_ok'),
    ).withColumn('cumplimiento_pct',
                 F.round(F.col('sla_ok') / F.col('total') * 100, 1))

    # Escritura
    print(f'Escribiendo resultados: {output_path}')
    metrics.coalesce(1).write.mode('overwrite').parquet(output_path)

    # Métricas en consola
    metrics.show(20, False)
    spark.stop()
    print('Pipeline ETL completado.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Pipeline ETL con Spark')
    parser.add_argument('--input', required=True, help='Ruta de entrada (Parquet)')
    parser.add_argument('--output', required=True, help='Ruta de salida (Parquet)')
    args = parser.parse_args()
    run_etl(args.input, args.output)
