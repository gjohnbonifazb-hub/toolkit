#!/usr/bin/env python3
"""
Genera un simulacro de examen interactivo en HTML.
Timer, scoring, navegación tipo plataforma UNIR.
Tema visual #003366, sidebar 80px, responsive.

Uso:
    python build_simulacro.py --questions preguntas.json --output simulacro.html
    python build_simulacro.py --subject "Asignatura" --output simulacro.html
"""

import argparse, json, os, sys
from datetime import datetime


HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{subject} — Simulacro de Examen</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family:'Segoe UI',system-ui,sans-serif; background:#f5f6fa; color:#2d3436; }}
  .layout {{ display:grid; grid-template-columns:80px 1fr; min-height:100vh; }}
  .sidebar {{ background:#003366; padding:.75rem .5rem; display:flex; flex-direction:column; align-items:center; gap:.5rem; }}
  .sidebar .q-btn {{ width:44px; height:44px; border-radius:50%; border:2px solid rgba(255,255,255,.3); background:transparent; color:white; font-weight:600; cursor:pointer; transition:.2s; }}
  .sidebar .q-btn:hover {{ background:rgba(255,255,255,.15); }}
  .sidebar .q-btn.active {{ background:#e74c3c; border-color:#e74c3c; }}
  .sidebar .q-btn.answered {{ background:#27ae60; border-color:#27ae60; }}
  .main {{ padding:2rem; max-width:800px; }}
  .header {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:2rem; }}
  .header h1 {{ font-size:1.5rem; color:#003366; }}
  .timer {{ font-size:1.3rem; font-weight:700; color:#e74c3c; font-variant-numeric:tabular-nums; }}
  .question {{ background:white; border-radius:12px; padding:2rem; box-shadow:0 2px 12px rgba(0,0,0,.08); margin-bottom:1.5rem; }}
  .question .q-num {{ color:#003366; font-weight:700; margin-bottom:.5rem; }}
  .question .q-text {{ font-size:1.1rem; margin-bottom:1.5rem; line-height:1.5; }}
  .options {{ display:flex; flex-direction:column; gap:.75rem; }}
  .options label {{ display:flex; align-items:center; gap:.75rem; padding:1rem; border:2px solid #e0e0e0; border-radius:8px; cursor:pointer; transition:.2s; }}
  .options label:hover {{ border-color:#003366; background:#f0f4ff; }}
  .options input[type="radio"]:checked + span {{ font-weight:600; color:#003366; }}
  .options input[type="radio"]:checked ~ label {{ border-color:#003366; background:#e8f0fe; }}
  .nav-buttons {{ display:flex; gap:1rem; justify-content:space-between; margin-top:1.5rem; }}
  .nav-buttons button {{ padding:.75rem 2rem; border:none; border-radius:8px; font-weight:600; cursor:pointer; transition:.2s; }}
  .btn-prev {{ background:#dfe6e9; color:#2d3436; }}
  .btn-next {{ background:#003366; color:white; }}
  .btn-submit {{ background:#e74c3c; color:white; }}
  .btn-prev:hover {{ background:#b2bec3; }}
  .btn-next:hover {{ background:#002244; }}
  .btn-submit:hover {{ background:#c0392b; }}
  .scorebar {{ background:white; border-radius:12px; padding:1rem 2rem; box-shadow:0 2px 12px rgba(0,0,0,.08); margin-bottom:1.5rem; display:flex; justify-content:space-between; }}
  .result {{ text-align:center; padding:3rem; }}
  .result .grade {{ font-size:4rem; font-weight:700; color:#003366; }}
  .result .grade.pass {{ color:#27ae60; }}
  .result .grade.fail {{ color:#e74c3c; }}
  @media (max-width:600px) {{ .layout {{ grid-template-columns:1fr; }} .sidebar {{ flex-direction:row; padding:.5rem; overflow-x:auto; }}}}
</style>
</head>
<body>
<div class="layout">
  <div class="sidebar" id="sidebar"></div>
  <div class="main">
    <div class="header">
      <h1>{subject}</h1>
      <div class="timer" id="timer">60:00</div>
    </div>
    <div class="scorebar" id="scorebar">
      <span>Preguntas: 0/{len(questions)}</span>
      <span id="scoreText">0%</span>
    </div>
    <div id="questionArea"></div>
    <div class="nav-buttons">
      <button class="btn-prev" onclick="prevQ()">◀ Anterior</button>
      <div>
        <button class="btn-submit" onclick="submitExam()" id="submitBtn" style="display:none">Finalizar</button>
      </div>
      <button class="btn-next" onclick="nextQ()">Siguiente ▶</button>
    </div>
  </div>
</div>
<script>
const QUESTIONS = {json_questions};
let current = 0;
let answers = {{}};
let timeLeft = 3600;
let timerRunning = true;

function renderSidebar() {{
  let html = '';
  for(let i=0;i<QUESTIONS.length;i++) {{
    html += `<button class="q-btn ${{i===current?'active':''}} ${{answers[i]!==undefined?'answered':''}}" onclick="goQ($i)">${{i+1}}</button>`;
  }}
  document.getElementById('sidebar').innerHTML = html;
}}

function renderQuestion() {{
  const q = QUESTIONS[current];
  let html = `<div class="question"><div class="q-num">Pregunta ${{current+1}} de ${{QUESTIONS.length}}</div>`;
  html += `<div class="q-text">${{q.q}}</div><div class="options">`;
  const letters = 'ABCD';
  for(let i=0;i<q.options.length;i++) {{
    const checked = answers[current]===i ? 'checked' : '';
    html += `<label><input type="radio" name="q${{current}}" value="${{i}}" ${{checked}} onchange="saveAnswer(${{current}},this.value)"><span>${{letters[i]}}. ${{q.options[i]}}</span></label>`;
  }}
  html += '</div></div>';
  document.getElementById('questionArea').innerHTML = html;
  renderSidebar();
  updateScore();
  document.getElementById('submitBtn').style.display = current===QUESTIONS.length-1?'inline-block':'none';
}}

function saveAnswer(i,v) {{ answers[i]=parseInt(v); renderSidebar(); updateScore(); }}

function updateScore() {{
  const n = Object.keys(answers).length;
  document.getElementById('scorebar').querySelector('span:first-child').textContent = `Preguntas: ${{n}}/${{QUESTIONS.length}}`;
}}

function goQ(i) {{ current=i; renderQuestion(); }}
function prevQ() {{ if(current>0){{current--;renderQuestion();}} }}
function nextQ() {{ if(current<QUESTIONS.length-1){{current++;renderQuestion();}} }}

function submitExam() {{
  timerRunning = false;
  let correct = 0;
  for(let i=0;i<QUESTIONS.length;i++) {{
    if(answers[i]===QUESTIONS[i].answer) correct++;
  }}
  const pct = Math.round(correct/QUESTIONS.length*100);
  const pass = pct >= 60;
  document.getElementById('questionArea').innerHTML = `
    <div class="result">
      <div class="grade ${{pass?'pass':'fail'}}">${{pct}}%</div>
      <h2>${{pass?'¡Aprobado!':'Necesitas repasar'}}</h2>
      <p>${{correct}} de ${{QUESTIONS.length}} correctas</p>
      <button class="btn-next" onclick="location.reload()" style="margin-top:2rem">Reintentar</button>
    </div>`;
  document.querySelector('.nav-buttons').style.display = 'none';
}}

function tick() {{
  if(!timerRunning) return;
  timeLeft--;
  const m = Math.floor(timeLeft/60);
  const s = timeLeft%60;
  document.getElementById('timer').textContent = `${{String(m).padStart(2,'0')}}:${{String(s).padStart(2,'0')}}`;
  if(timeLeft<=0) submitExam();
}}
setInterval(tick,1000);
renderQuestion();
</script>
</body>
</html>'''


def load_questions(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def default_questions(subject):
    return [
        {'q': f'¿Cuál es la característica principal de {subject}?',
         'options': ['Rendimiento', 'Escalabilidad', 'Seguridad', 'Todas las anteriores'],
         'answer': 3},
        {'q': '¿Qué herramienta se usa para...?',
         'options': ['Opción A', 'Opción B', 'Opción C', 'Opción D'],
         'answer': 0},
    ]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generar simulacro HTML')
    parser.add_argument('--questions', help='Archivo JSON de preguntas')
    parser.add_argument('--subject', default='Asignatura', help='Nombre de la asignatura')
    parser.add_argument('--output', required=True, help='Archivo HTML de salida')
    args = parser.parse_args()

    if args.questions and os.path.isfile(args.questions):
        questions = load_questions(args.questions)
    else:
        print(f'Usando preguntas por defecto (especifique --questions para personalizar)')
        questions = default_questions(args.subject)

    json_questions = json.dumps(questions, ensure_ascii=False)
    html = HTML_TEMPLATE.format(
        subject=args.subject,
        len=len(questions),
        questions=questions,
        json_questions=json_questions
    )

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Simulacro generado: {args.output} ({len(questions)} preguntas)')
