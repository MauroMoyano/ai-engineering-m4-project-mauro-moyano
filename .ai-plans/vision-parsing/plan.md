# Plan — Parsing multimodal (GPT-4o Vision)

## Objetivo
Extraer el texto de contratos legales escaneados (imagen original + enmienda)
respetando la jerarquía documental (cláusulas, subtítulos, párrafos), para
alimentar a los agentes de análisis con texto estructurado en vez de imagen
cruda.

## Scope

**IN:**
- `src/image_parser.py` — `parse_contract_image()` con GPT-4o Vision,
  `"detail": "high"`.
- Marcado explícito de texto ilegible como `[ILEGIBLE]` para trazabilidad de
  problemas de calidad de imagen.

**OUT:**
- OCR tradicional (Tesseract, etc.) — se descartó a favor de Vision por mejor
  manejo de layout complejo.

## Estado
`hecho`

## Bitácora

- **2026-04-16** — Implementado `parse_contract_image()`. Decisión: usar
  `detail: high` para maximizar precisión pese al costo mayor por imagen.
