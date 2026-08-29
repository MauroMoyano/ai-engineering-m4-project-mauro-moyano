# Plan — Trazabilidad end-to-end (Langfuse)

## Objetivo
Tener visibilidad completa de cada corrida del pipeline: qué se le mandó a
cada modelo, qué devolvió, y en qué etapa falló si falló.

## Scope

**IN:**
- Traza raíz `contract-analysis` con spans hijos: `parse_original_contract`,
  `parse_amendment_contract` (Vision), `contextualization_agent`,
  `extraction_agent` (generations).
- Uso de Langfuse v4 con `start_as_current_observation()` (context manager)
  para garantizar cierre de span incluso ante excepción.
- Cada span registra inputs relevantes, output (preview o estructura),
  metadata de ejecución y estado (éxito/error).

**OUT:**
- Alertas o dashboards custom sobre las trazas — se usa el dashboard nativo de
  Langfuse cloud tal cual.

## Estado
`hecho`

## Bitácora

- **2026-04-16** — Instrumentado el pipeline completo con Langfuse v4.
