#!/usr/bin/env python3
"""
Orquestador de agentes: flujo de trabajo multi-agente con memoria compartida.
Ejecuta tareas en paralelo y consolida resultados.

Arquitectura:
  User Request → Orchestrator → [Extract, Transform, Load] → Consolidate → Response

Uso:
    python agent_orchestrator.py --task "Generar reporte de ventas Q1"
    python agent_orchestrator.py --pipeline data-pipeline.json
"""

import argparse, json, os, sys
from concurrent.futures import ThreadPoolExecutor, as_completed


class AgentOrchestrator:
    def __init__(self, max_workers=3):
        self.memory = {}
        self.max_workers = max_workers

    def run_task(self, task_def):
        """Ejecuta un flujo de trabajo definido en JSON."""
        steps = task_def.get('steps', [])
        results = {}

        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            futures = {}
            for step in steps:
                agent_type = step.get('agent', 'generic')
                action = step.get('action', '')
                deps = step.get('depends_on', [])

                # Resolver dependencias
                for d in deps:
                    if d not in results:
                        print(f'  Esperando dependencia: {d}')
                        # En un sistema real, bloquearía hasta que esté listo

                print(f'  Lanzando agente [{agent_type}]: {action[:50]}...')
                futures[pool.submit(self._execute, step)] = step['name']

            for future in as_completed(futures):
                name = futures[future]
                try:
                    results[name] = future.result()
                    self.memory[name] = results[name]
                except Exception as e:
                    results[name] = {'error': str(e)}
                    print(f'  ERROR en paso [{name}]: {e}')

        # Consolidar
        return {'results': results, 'memory_keys': list(self.memory.keys())}

    def _execute(self, step):
        """Simula ejecución de un agente especializado."""
        import time, random
        time.sleep(random.uniform(0.5, 1.5))  # simular trabajo
        return {
            'status': 'ok',
            'agent': step.get('agent'),
            'output': f'Resultado de: {step.get("action", "")}'
        }


def load_pipeline(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Orquestador de agentes')
    parser.add_argument('--task', help='Descripción de la tarea')
    parser.add_argument('--pipeline', help='Archivo JSON de pipeline')
    parser.add_argument('--workers', type=int, default=3, help='Máximo workers paralelos')
    args = parser.parse_args()

    orchestrator = AgentOrchestrator(max_workers=args.workers)

    if args.pipeline:
        task_def = load_pipeline(args.pipeline)
        print(f'Ejecutando pipeline: {args.pipeline}')
        result = orchestrator.run_task(task_def)
        print(f'Completado. Pasos: {len(result["results"])}')
    elif args.task:
        print(f'Tarea recibida: {args.task}')
        print('Use --pipeline para un flujo de trabajo definido en JSON.')
    else:
        print('Especifique --task o --pipeline')
        sys.exit(1)
