# Plan — Contratos para evaluación en vivo

## Objetivo
Tener un tercer par de contratos (distinto a los dos de `data/test_contracts/`
documentados en el README) para usar en la evaluación en vivo del M4, sin
depender de los pares ya usados en las demos previas.

## Scope

**IN:**
- `scripts/generate_evaluacion_en_vivo.py` — genera
  `evaluacion_en_vivo_original.png` / `evaluacion_en_vivo_amendment.png`.
- Caso: Contrato de Licencia de Software (DigitalHub S.A. / CloudOps S.R.L.),
  la adenda modifica alcance de licencias, agrega SLA y cambia precio.
- Reutiliza `generate_contract_image()` de `generate_test_contracts.py`.

**OUT:**
- Documentar este tercer par en el README principal — pendiente, hoy solo
  están documentados Par 1 y Par 2.

## Estado
`hecho` (código) — **pendiente:** sumar este par al README junto a Par 1 y Par 2.

## Bitácora

- **2026-04-24** — Agregado en el commit `feat: flujo de exposicion`, junto
  con los ajustes en `models.py` y `extraction_agent.py` que necesitaba este
  caso.
