# Contratos de Prueba — LegalMove Contract Analyzer

Este directorio contiene los pares de contratos de prueba para validar el pipeline de comparacion.

## Par 1: Contrato de Servicios Profesionales (cambios simples)

| Archivo | Descripcion |
|---------|-------------|
| `pair1_original.png` | Contrato de servicios entre TechCorp S.A. y Juan Perez Consulting. Vigencia: ene 2024 – ene 2025. Honorarios: $150.000/mes. |
| `pair1_amendment.png` | Adenda N°1: modifica la fecha de vencimiento (hasta jul 2025) y aumenta los honorarios a $220.000/mes. |

**Cambios esperados en el output:**
- `sections_changed`: ["Clausula 2 - Plazo de Vigencia", "Clausula 3 - Honorarios y Forma de Pago"]
- `topics_touched`: ["Plazo contractual", "Remuneracion"]

## Par 2: Acuerdo de Confidencialidad NDA (cambios complejos)

| Archivo | Descripcion |
|---------|-------------|
| `pair2_original.png` | NDA entre InnovateSoft S.R.L. y Desarrollo Digital S.A. Alcance: solo Argentina. |
| `pair2_amendment.png` | Adenda N°1: amplia el alcance al MERCOSUR, elimina restriccion de uso academico, agrega Clausula 8 sobre propiedad intelectual derivada. |

**Cambios esperados en el output:**
- `sections_changed`: ["Clausula 3 - Alcance Territorial", "Clausula 4 - Restricciones de Uso (inciso d eliminado)", "Clausula 8 - Propiedad Intelectual Derivada (nueva)"]
- `topics_touched`: ["Alcance territorial", "Restricciones de uso", "Propiedad intelectual", "Investigacion y desarrollo"]

## Como regenerar las imagenes

```bash
uv run python scripts/generate_test_contracts.py
# o bien
make generate-contracts
```
