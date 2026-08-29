# Plan — Agentes de contextualización y extracción

## Objetivo
Separar el análisis en dos agentes especializados para evitar sesgo y
facilitar debugging: uno construye el mapa estructural del contrato, el otro
identifica los cambios sobre ese mapa ya construido.

## Scope

**IN:**
- `src/agents/contextualization_agent.py` — `ContextualizationAgent`
  (temperatura 0.1). Construye el mapa contextual sin analizar cambios.
- `src/agents/extraction_agent.py` — `ExtractionAgent` (temperatura 0.0).
  Identifica diferencias con el mapa ya construido, máxima precisión factual.
- Orquestación vía `langchain` + `langchain-openai` en `src/main.py`.

**OUT:**
- Un único agente monolítico (se descartó: mezclaba comprensión estructural
  con detección de cambios y era más difícil de auditar por etapa).

## Estado
`hecho`

## Bitácora

- **2026-04-16** — Implementados ambos agentes. Decisión: la separación en dos
  temperaturas distintas (0.1 vs 0.0) refleja que el primero necesita algo de
  flexibilidad interpretativa y el segundo necesita precisión factual estricta.
