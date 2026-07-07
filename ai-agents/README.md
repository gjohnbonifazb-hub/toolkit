# AI Agents

Infraestructura de agentes de IA: servidores MCP, skills personalizados y orquestación multi-agente. Construido sobre Model Context Protocol (MCP) para extender capacidades de LLMs.

## Componentes

### MCP Servers (8 activos)
| Servidor | Propósito |
|----------|-----------|
| `vision-bridge` | Gemini Vision API — da capacidad visual a modelos de texto |
| `obsidian` | Acceso al vault de conocimiento (tesis, notas) |
| `gdrive` | Google Drive — Docs, Sheets, archivos |
| `filesystem` | Navegación y manipulación de archivos |
| `mongodb` | Consultas a base de datos TFM (~480K registros) |
| `mysql` | Base de datos local |
| `r-executor` | Ejecución de scripts R para análisis estadístico |
| `system-orchestrator` | Lanzamiento de apps, health checks |
| `reasoning-engine` | Razonamiento profundo multi-modelo |

### Skills Personalizados (5)
- **pre-flight:** Gate de seguridad — checklist obligatorio antes de cada operación
- **persistencia-sesion:** Persistencia de contexto entre sesiones y modelos
- **model-router:** Routing automático entre DeepSeek, Gemini, Groq según tarea
- **ciclo-universal:** Metodología 6 fases para proyectos complejos
- **orchestration-protocol:** Protocolo de orquestación multi-agente

### Routing Multi-Modelo
| Pool | Modelo | Cuándo |
|------|--------|--------|
| 🟢 A | DeepSeek V4 Flash | Default: código, escritura, análisis |
| 🔵 B | Gemini 2.5 Flash (1M ctx) | Visión, OCR, contexto largo |
| 🟡 C | Groq Llama 4 Scout | Razonamiento profundo, debugging |

## Stack
- **Framework:** OpenCode 1.15.5, MCP Protocol
- **Modelos:** DeepSeek, Gemini 2.5 Flash, Groq (Llama 4 Scout)
- **Lenguajes:** Python (FastMCP), TypeScript
- **Persistencia:** Memory MCP, plugin persistent-context.ts
