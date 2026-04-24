"""Modelos Pydantic para la salida validada del sistema de comparacion de contratos."""

from typing import List
from pydantic import BaseModel, Field


class ContractChangeOutput(BaseModel):
    """Schema de salida estructurada del pipeline de comparacion de contratos."""

    sections_changed: List[str] = Field(
        description=(
            "Lista de identificadores o titulos de las secciones/clausulas del contrato "
            "que fueron modificadas por la enmienda. Ejemplo: ['Clausula 3 - Honorarios', "
            "'Clausula 7 - Vigencia']."
        )
    )
    topics_touched: List[str] = Field(
        description=(
            "Lista de categorias legales o comerciales afectadas por los cambios. "
            "Ejemplo: ['Remuneracion', 'Plazo contractual', 'Confidencialidad', "
            "'Alcance territorial', 'Responsabilidad civil']."
        )
    )
    summary_of_the_change: str = Field(
        description=(
            "Descripcion detallada y precisa de todos los cambios introducidos por la enmienda. "
            "Debe incluir: que se modifico, como cambia respecto al original, y el impacto legal "
            "esperado. Minimo 100 palabras."
        )
    )
    number_of_changes: int = Field(
        description=(
            "Un numero que represente la cantidad de cambios realizaods en el contrato."
        )
    )
    