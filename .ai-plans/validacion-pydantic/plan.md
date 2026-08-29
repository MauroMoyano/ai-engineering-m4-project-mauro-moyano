# Plan — Validación de output (Pydantic)

## Objetivo
Garantizar que el output final del pipeline sea JSON estructurado y validado,
tolerante a las variaciones típicas de una respuesta LLM (markdown, texto
extra, JSON mal formado).

## Scope

**IN:**
- `src/models.py` — `ContractChangeOutput` (`sections_changed`,
  `topics_touched`, `summary_of_the_change`).
- Parser robusto en `ExtractionAgent` con `model_validate()` + fallback que
  limpia bloques de código markdown y texto adicional antes de parsear.
- `RuntimeError` explícito si la validación falla, para permitir reintento o
  debugging claro.

**OUT:**
- Reintento automático ante fallo de validación — hoy se corta con error, no
  hay retry loop.

## Estado
`hecho`

## Bitácora

- **2026-04-16** — Modelo y parser implementados.
- **2026-04-24** — `src/models.py` y `extraction_agent.py` extendidos (commit
  `feat: flujo de exposicion`) para soportar el caso de evaluación en vivo.
