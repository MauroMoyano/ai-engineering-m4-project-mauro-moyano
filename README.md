# LegalMove — Sistema Multi-Agente de Comparacion de Contratos

Sistema autonomo que procesa imagenes escaneadas de contratos legales (original + enmienda), extrae el texto mediante GPT-4o Vision y utiliza un equipo de dos agentes especializados para identificar, clasificar y resumir los cambios legales aplicados. El output final es un JSON validado por Pydantic con trazabilidad completa en Langfuse.

## Arquitectura

```mermaid
flowchart TD
    ImgOrig["Imagen original (PNG/JPEG)"] --> Vision1["GPT-4o Vision\nparse_contract_image()"]
    ImgAmend["Imagen enmienda (PNG/JPEG)"] --> Vision2["GPT-4o Vision\nparse_contract_image()"]

    Vision1 -->|texto original| Ctx["ContextualizationAgent\nAnalista Legal Senior"]
    Vision2 -->|texto enmienda| Ctx

    Ctx -->|mapa contextual| Ext["ExtractionAgent\nAuditor Legal Experto"]
    Vision1 -->|texto original| Ext
    Vision2 -->|texto enmienda| Ext

    Ext -->|JSON crudo| Val["Validacion Pydantic\nContractChangeOutput"]
    Val --> Out["JSON estructurado\noutputs/analysis_*.json"]

    subgraph langfuse_trace ["Langfuse Trace: contract-analysis"]
        Vision1
        Vision2
        Ctx
        Ext
    end
```

### Jerarquia de trazas en Langfuse

```
contract-analysis                (span raiz)
├── parse_original_contract      (span — GPT-4o Vision)
├── parse_amendment_contract     (span — GPT-4o Vision)
├── contextualization_agent      (generation — GPT-4o)
└── extraction_agent             (generation — GPT-4o)
```

## Stack tecnico

| Componente | Uso |
|---|---|
| `openai` (GPT-4o Vision) | Extraccion de texto de imagenes de contratos |
| `langchain` + `langchain-openai` | Implementacion y orquestacion de agentes |
| `pydantic` v2 | Validacion del output estructurado |
| `langfuse` v4 | Trazabilidad completa del pipeline |
| `Pillow` | Generacion de imagenes de contratos de prueba |
| `uv` | Gestion de dependencias y entorno virtual |

## Estructura del proyecto

```
M4 Project Mauro Moyano/
├── .env.example                        # Template de variables de entorno
├── .gitignore
├── pyproject.toml                      # Dependencias (gestionadas con uv)
├── Makefile                            # Comandos de uso rapido
├── README.md
├── data/
│   └── test_contracts/
│       ├── README.md                   # Descripcion de los pares de contratos
│       ├── pair1_original.png          # Contrato de servicios original
│       ├── pair1_amendment.png         # Adenda par 1 (cambios simples)
│       ├── pair2_original.png          # NDA original
│       └── pair2_amendment.png         # Adenda par 2 (cambios complejos)
├── outputs/                            # JSONs de resultados (generados al ejecutar)
├── scripts/
│   └── generate_test_contracts.py      # Generador de imagenes de contratos de prueba
└── src/
    ├── __init__.py
    ├── main.py                         # Entry point CLI y pipeline principal
    ├── config.py                       # Configuracion centralizada
    ├── image_parser.py                 # Parsing multimodal con GPT-4o Vision
    ├── models.py                       # Modelo Pydantic ContractChangeOutput
    └── agents/
        ├── __init__.py
        ├── contextualization_agent.py  # Agente 1: mapa contextual
        └── extraction_agent.py         # Agente 2: extraccion de cambios
```

## Setup

### 1. Prerequisitos

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) instalado
- Cuenta en [OpenAI](https://platform.openai.com/) con acceso a GPT-4o
- Cuenta en [Langfuse](https://cloud.langfuse.com/) (plan gratuito disponible)

### 2. Clonar e instalar

```bash
git clone <repo-url>
cd "M4 Project Mauro Moyano"
uv sync
```

### 3. Configurar variables de entorno

```bash
cp .env.example .env
```

Editar `.env` con tus credenciales:

```env
OPENAI_API_KEY=sk-proj-...

LANGFUSE_PUBLIC_KEY=pk-lf-...
LANGFUSE_SECRET_KEY=sk-lf-...
LANGFUSE_HOST=https://us.cloud.langfuse.com
```

> Para obtener las keys de Langfuse: crear proyecto en [cloud.langfuse.com](https://cloud.langfuse.com) → Settings → API Keys.

### 4. Generar contratos de prueba

```bash
make generate-contracts
# o bien:
uv run python scripts/generate_test_contracts.py
```

## Uso

### CLI (forma principal)

```bash
uv run python -m src.main <path_original> <path_enmienda>
```

**Ejemplo con Par 1 (cambios simples):**

```bash
uv run python -m src.main \
  data/test_contracts/pair1_original.png \
  data/test_contracts/pair1_amendment.png
```

**Ejemplo con Par 2 (cambios complejos):**

```bash
uv run python -m src.main \
  data/test_contracts/pair2_original.png \
  data/test_contracts/pair2_amendment.png
```

### Makefile

```bash
make run-pair1    # Ejecuta el pipeline con el Par 1
make run-pair2    # Ejecuta el pipeline con el Par 2
make run ORIGINAL=mi_contrato.png AMENDMENT=mi_adenda.png
make generate-contracts  # Regenera las imagenes de prueba
make lint         # Verifica el codigo con ruff
```

## Output

El pipeline guarda un JSON en `outputs/` con la siguiente estructura:

```json
{
  "metadata": {
    "original_contract": "data/test_contracts/pair1_original.png",
    "amendment_contract": "data/test_contracts/pair1_amendment.png",
    "analyzed_at": "2024-04-15T10:30:00"
  },
  "result": {
    "sections_changed": [
      "Clausula 2 - Plazo de Vigencia",
      "Clausula 3 - Honorarios y Forma de Pago"
    ],
    "topics_touched": [
      "Plazo contractual",
      "Remuneracion"
    ],
    "summary_of_the_change": "La Adenda N°1 introduce dos modificaciones..."
  }
}
```

### Schema Pydantic (ContractChangeOutput)

| Campo | Tipo | Descripcion |
|---|---|---|
| `sections_changed` | `List[str]` | Identificadores de clausulas modificadas |
| `topics_touched` | `List[str]` | Categorias legales/comerciales afectadas |
| `summary_of_the_change` | `str` | Descripcion detallada de todos los cambios |

## Contratos de prueba

### Par 1 — Contrato de Servicios (cambios simples)

- **Original:** Contrato entre TechCorp S.A. y Juan Perez Consulting. Honorarios: $150.000/mes, vigencia hasta ene 2025.
- **Adenda:** Modifica honorarios a $220.000/mes y extiende vigencia hasta jul 2025.

### Par 2 — Acuerdo de Confidencialidad NDA (cambios complejos)

- **Original:** NDA entre InnovateSoft S.R.L. y Desarrollo Digital S.A. Alcance: solo Argentina.
- **Adenda:** Amplia el alcance al MERCOSUR, elimina restriccion de uso academico (inciso d de Clausula 4) y agrega Clausula 8 sobre propiedad intelectual derivada.

## Decisiones tecnicas

### GPT-4o Vision para parsing
Se utiliza GPT-4o con `"detail": "high"` para maximizar la precision en la extraccion de texto. El system prompt instruye al modelo a respetar la jerarquia documental (clausulas, subtitulos, parrafos) y marcar texto ilegible como `[ILEGIBLE]`, garantizando trazabilidad de problemas de calidad de imagen.

### Separacion en dos agentes
La arquitectura de dos agentes permite separar responsabilidades:
- **ContextualizationAgent** (temperatura 0.1): Construye un mapa estructural. Al no analizar cambios, evita sesgo en la etapa de extraccion.
- **ExtractionAgent** (temperatura 0.0): Con el mapa ya construido, puede enfocarse exclusivamente en identificar diferencias con maxima precision factual.

Esta separacion tambien facilita debugging: si el analisis es incorrecto, se puede auditar en que etapa fallo (parsing, contextualizacion o extraccion) usando las trazas de Langfuse.

### Validacion Pydantic con fallback de parsing JSON
El ExtractionAgent usa `model_validate()` con un parser robusto que maneja bloques de codigo markdown, respuestas con texto adicional y JSON malformado. Si la validacion falla, se lanza un `RuntimeError` con el mensaje claro, permitiendo reintento o debugging.

### Langfuse v4 con context managers
Se usa la API de Langfuse v4 con `start_as_current_observation()` (context manager), que garantiza el cierre automatico de cada span incluso ante excepciones. Cada span registra: inputs relevantes, output (preview o estructura), metadata de ejecucion y el estado (exito/error).
