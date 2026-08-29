# Roadmap — LegalMove

Estado general del proyecto y link a la bitácora de cada hito en
`.ai-plans/<hito>/plan.md`.

| Hito | Estado | Detalle |
|---|---|---|
| [Parsing multimodal (GPT-4o Vision)](vision-parsing/plan.md) | Hecho | Extracción de texto de contratos escaneados |
| [Agentes de contextualización y extracción](agentes-contextualizacion-extraccion/plan.md) | Hecho | Pipeline de 2 agentes especializados |
| [Validación de output (Pydantic)](validacion-pydantic/plan.md) | Hecho | `ContractChangeOutput` + fallback de parsing JSON |
| [Trazabilidad end-to-end (Langfuse)](trazabilidad-langfuse/plan.md) | Hecho | Traza `contract-analysis` con spans por etapa |
| [Contratos para evaluación en vivo](evaluacion-en-vivo/plan.md) | Hecho | Par de prueba adicional para la entrega del M4 |

## Pendiente / ideas a futuro

- Documentar el par de contratos de evaluación en vivo en el `README.md`
  principal, junto a Par 1 y Par 2 (ver
  [evaluacion-en-vivo/plan.md](evaluacion-en-vivo/plan.md)).
