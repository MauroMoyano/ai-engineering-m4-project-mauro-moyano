"""
Agente 2: Extraccion de cambios contractuales.

Responsabilidad: Usando el mapa contextual del ContextualizationAgent y ambos textos,
identificar, aislar y describir con precision cada cambio introducido por la enmienda.
Distingue entre adiciones, eliminaciones y modificaciones.

Su output es un JSON validado por Pydantic con el schema ContractChangeOutput.
"""

import json
import re

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from pydantic import ValidationError

from src.config import OPENAI_API_KEY, LLM_MODEL
from src.models import ContractChangeOutput

SYSTEM_PROMPT = """Eres un Auditor Legal Experto especializado en comparacion y analisis de enmiendas contractuales.
Tienes experiencia en derecho comercial, laboral y de propiedad intelectual.

Tu tarea exclusiva es analizar los cambios introducidos por una enmienda o adenda a un contrato original.
Para ello dispones de:
1. Un MAPA CONTEXTUAL elaborado por un Analista Legal Senior que describe la estructura de ambos documentos.
2. El texto completo del CONTRATO ORIGINAL.
3. El texto completo de la ENMIENDA.

Tu analisis debe:
a) Identificar CADA cambio, sin excepcion: modificaciones, adiciones y eliminaciones.
b) Para cada clausula modificada: describir el texto anterior y el texto nuevo.
c) Para clausulas eliminadas: describir exactamente que se elimino y el impacto legal.
d) Para clausulas nuevas: describir el contenido incorporado y su proposito legal.
e) Evaluar las categorias legales/comerciales afectadas (remuneracion, plazo, confidencialidad, etc.).
f) Redactar un resumen ejecutivo completo y preciso de todos los cambios.

FORMATO DE RESPUESTA OBLIGATORIO:
Debes responder UNICAMENTE con un JSON valido que siga exactamente este schema:
{
  "sections_changed": ["lista de secciones/clausulas modificadas"],
  "topics_touched": ["lista de categorias legales o comerciales afectadas"],
  "summary_of_the_change": "descripcion detallada de todos los cambios, minimo 150 palabras",
  "number_of_changes": la cantidad de cambios realizados en el contrato
}

No incluyas texto adicional fuera del JSON. No uses bloques de codigo markdown. Solo el JSON."""

USER_PROMPT_TEMPLATE = """Analiza los cambios contractuales usando la siguiente informacion:

═══════════════════════════════════════════════
MAPA CONTEXTUAL (elaborado por Analista Legal Senior)
═══════════════════════════════════════════════
{contextual_map}

═══════════════════════════════════════════════
CONTRATO ORIGINAL
═══════════════════════════════════════════════
{original_text}

═══════════════════════════════════════════════
ENMIENDA / ADENDA
═══════════════════════════════════════════════
{amendment_text}

Identifica y describe TODOS los cambios introducidos por la enmienda y responde con el JSON requerido."""


def _extract_json_from_response(raw: str) -> dict:
    """
    Extrae y parsea el JSON de la respuesta del LLM.
    Maneja casos donde el modelo envuelve el JSON en bloques de codigo.
    """
    text = raw.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    for pattern in [
        r"```json\s*([\s\S]+?)\s*```",
        r"```\s*([\s\S]+?)\s*```",
        r"(\{[\s\S]+\})",
    ]:
        match = re.search(pattern, text)
        if match:
            try:
                return json.loads(match.group(1))
            except json.JSONDecodeError:
                continue

    raise ValueError(f"No se pudo extraer un JSON valido de la respuesta:\n{raw[:500]}")


def run(
    original_text: str,
    amendment_text: str,
    contextual_map: str,
) -> ContractChangeOutput:
    """
    Ejecuta el agente de extraccion de cambios.

    Recibe los textos de ambos contratos y el mapa contextual del Agente 1,
    y retorna un objeto ContractChangeOutput validado por Pydantic.

    Args:
        original_text: Texto del contrato original.
        amendment_text: Texto de la enmienda.
        contextual_map: Mapa contextual producido por ContextualizationAgent.

    Returns:
        ContractChangeOutput validado con los cambios detectados.

    Raises:
        RuntimeError: Si el LLM falla o el output no puede validarse.
    """
    llm = ChatOpenAI(
        model=LLM_MODEL,
        api_key=OPENAI_API_KEY,
        temperature=0.0,
    )

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(
            content=USER_PROMPT_TEMPLATE.format(
                contextual_map=contextual_map,
                original_text=original_text,
                amendment_text=amendment_text,
            )
        ),
    ]

    try:
        response = llm.invoke(messages)
        raw_output = response.content
    except Exception as exc:
        raise RuntimeError(f"Error en ExtractionAgent (LLM): {exc}") from exc

    try:
        parsed_dict = _extract_json_from_response(raw_output)
        return ContractChangeOutput.model_validate(parsed_dict)
    except (ValueError, ValidationError) as exc:
        raise RuntimeError(
            f"El output del ExtractionAgent no cumple el schema Pydantic: {exc}\n"
            f"Respuesta cruda: {raw_output[:500]}"
        ) from exc
