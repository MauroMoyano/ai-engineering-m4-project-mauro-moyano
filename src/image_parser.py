"""
Parsing multimodal de imagenes de contratos usando GPT-4o Vision.

Funciones:
    validate_image_path    -- valida existencia y formato del archivo
    encode_image_to_base64 -- codifica la imagen en base64
    parse_contract_image   -- llama a GPT-4o Vision y retorna el texto del contrato
"""

import base64
from pathlib import Path

from openai import OpenAI

from src.config import OPENAI_API_KEY, VISION_MODEL, VISION_MAX_TOKENS, SUPPORTED_IMAGE_FORMATS

VISION_SYSTEM_PROMPT = """Eres un experto en analisis documental legal con capacidad de vision.
Tu unica tarea es extraer el texto completo y exacto de documentos legales escaneados o fotografiados.

Reglas estrictas:
1. Extrae TODO el texto visible en la imagen, sin omitir ninguna parte.
2. Respeta la jerarquia del documento: titulos, numeros de clausula, subtitulos y parrafos.
3. Conserva la estructura original: si hay una clausula numerada, mantene el numero y el titulo.
4. No interpretes, no resumas, no agregues comentarios propios.
5. Si hay texto ilegible o parcialmente visible, indicalo con [ILEGIBLE].
6. Preserva los espacios y saltos de linea que estructuran el documento.
7. Si el documento tiene firma o pie de pagina, incluyelos al final."""

VISION_USER_PROMPT = """Extrae el texto completo de este documento legal de forma fiel y estructurada.
Mantene la jerarquia de clausulas, numeracion y formato del documento original."""


def validate_image_path(image_path: str | Path) -> Path:
    """
    Valida que el archivo existe y tiene un formato de imagen soportado.

    Returns:
        Path resuelto y validado.

    Raises:
        FileNotFoundError: Si el archivo no existe.
        ValueError: Si el formato no es soportado.
    """
    path = Path(image_path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"Archivo no encontrado: {path}")
    if not path.is_file():
        raise ValueError(f"La ruta no corresponde a un archivo: {path}")
    if path.suffix.lower() not in SUPPORTED_IMAGE_FORMATS:
        raise ValueError(
            f"Formato no soportado: '{path.suffix}'. "
            f"Formatos validos: {', '.join(SUPPORTED_IMAGE_FORMATS)}"
        )
    return path


def encode_image_to_base64(image_path: Path) -> str:
    """
    Lee el archivo de imagen y lo codifica en base64.

    Raises:
        IOError: Si no se puede leer el archivo.
    """
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def _get_media_type(image_path: Path) -> str:
    """Determina el media type MIME segun la extension del archivo."""
    return {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}.get(
        image_path.suffix.lower(), "image/jpeg"
    )


def parse_contract_image(image_path: str | Path) -> str:
    """
    Parsea una imagen de contrato usando GPT-4o Vision y retorna el texto extraido.

    Args:
        image_path: Ruta a la imagen del contrato (JPEG o PNG).

    Returns:
        Texto completo extraido del contrato.

    Raises:
        FileNotFoundError: Si la imagen no existe.
        ValueError: Si el formato no es soportado.
        RuntimeError: Si la API de OpenAI falla.
    """
    path = validate_image_path(image_path)
    image_b64 = encode_image_to_base64(path)
    media_type = _get_media_type(path)

    client = OpenAI(api_key=OPENAI_API_KEY)

   # TODO: refactorice this function for new method api

    try:
        response = client.chat.completions.create(
            model=VISION_MODEL,
            max_tokens=VISION_MAX_TOKENS,
            messages=[
                {"role": "system", "content": VISION_SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{media_type};base64,{image_b64}",
                                "detail": "high",
                            },
                        },
                        {"type": "text", "text": VISION_USER_PROMPT},
                    ],
                },
            ],
        )
        return response.choices[0].message.content or ""

    except Exception as exc:
        raise RuntimeError(f"Error al parsear la imagen '{path.name}': {exc}") from exc
