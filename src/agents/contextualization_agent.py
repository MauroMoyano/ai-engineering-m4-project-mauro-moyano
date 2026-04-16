"""
Agente 1: Contextualizacion de contratos.

Responsabilidad: Recibir ambos textos parseados (original y enmienda) y producir
un mapa contextual que identifique la estructura de cada documento, las correspondencias
entre secciones y el proposito de cada bloque. Este mapa sera utilizado por el
ExtractionAgent para identificar cambios con precision.

NO extrae cambios; solo construye contexto estructural para el analisis posterior.
"""

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

from src.config import OPENAI_API_KEY, LLM_MODEL

SYSTEM_PROMPT = """Eres un Analista Legal Senior especializado en documentacion contractual.
Tu expertise es comprender la estructura y organizacion de contratos legales, incluyendo
contratos de servicios, acuerdos de confidencialidad, contratos de trabajo y todo tipo
de instrumentos juridicos.

Tu tarea especifica en este pipeline es:
1. Leer el contrato ORIGINAL y mapear su estructura: identificar cada seccion, clausula
   o bloque, su numero (si aplica), su titulo y su proposito legal.
2. Leer la ENMIENDA/ADENDA y mapear su estructura de la misma manera.
3. Establecer correspondencias: que secciones del original se corresponden con que partes
   de la enmienda (modificaciones directas, eliminaciones, adiciones).
4. Producir un MAPA CONTEXTUAL detallado y estructurado que sirva como guia para que
   un segundo analista pueda identificar exactamente que cambio en cada parte del contrato.

Formato de salida requerido:
- Usa encabezados claros (ESTRUCTURA DEL ORIGINAL, ESTRUCTURA DE LA ENMIENDA, MAPA DE CORRESPONDENCIAS).
- Lista numerada para las secciones de cada documento.
- Tabla o lista de correspondencias indicando: seccion original → accion (modificada/eliminada/sin cambios) → parte de la enmienda.
- Seccion de SECCIONES NUEVAS para clausulas o articulos agregados por la enmienda.

NO analices ni describas los cambios de contenido; solo mapea la estructura y establece correspondencias."""

USER_PROMPT_TEMPLATE = """A continuacion tienes dos documentos legales para analizar estructuralmente.

═══════════════════════════════════════════════
DOCUMENTO 1: CONTRATO ORIGINAL
═══════════════════════════════════════════════
{original_text}

═══════════════════════════════════════════════
DOCUMENTO 2: ENMIENDA / ADENDA
═══════════════════════════════════════════════
{amendment_text}

Por favor, produce el MAPA CONTEXTUAL completo siguiendo el formato indicado en tus instrucciones.
Identifica con precision cada seccion de ambos documentos y establece sus correspondencias."""


def run(original_text: str, amendment_text: str) -> str:
    """
    Ejecuta el agente de contextualizacion.

    Recibe los textos parseados de ambos contratos y retorna un mapa contextual
    estructurado que describe la organizacion de cada documento y las correspondencias
    entre secciones.

    Args:
        original_text: Texto extraido del contrato original via GPT-4o Vision.
        amendment_text: Texto extraido de la enmienda via GPT-4o Vision.

    Returns:
        Mapa contextual como string estructurado.

    Raises:
        RuntimeError: Si el LLM falla.
    """
    llm = ChatOpenAI(
        model=LLM_MODEL,
        api_key=OPENAI_API_KEY,
        temperature=0.1,
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(
            content=USER_PROMPT_TEMPLATE.format(
                original_text=original_text,
                amendment_text=amendment_text,
            )
        ),
    ]

    try:
        response = llm.invoke(messages)
        return response.content
    except Exception as exc:
        raise RuntimeError(f"Error en ContextualizationAgent: {exc}") from exc
