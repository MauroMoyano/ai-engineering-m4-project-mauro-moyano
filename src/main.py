"""
Pipeline principal del sistema LegalMove Contract Analyzer.

Entry point CLI:
    uv run python -m src.main <path_original> <path_enmienda>

Flujo orquestado con trazabilidad Langfuse v4:
    contract-analysis (trace raiz)
    ├── parse_original_contract  (span)
    ├── parse_amendment_contract (span)
    ├── contextualization_agent  (span)
    └── extraction_agent         (span)
"""

import sys
import json
from datetime import datetime
from pathlib import Path

from src.config import (
    OPENAI_API_KEY,
    LANGFUSE_PUBLIC_KEY,
    LANGFUSE_SECRET_KEY,
    LANGFUSE_HOST,
    OUTPUTS_DIR,
)
from src.image_parser import parse_contract_image, validate_image_path
from src.agents import contextualization_agent, extraction_agent
from src.models import ContractChangeOutput


def _init_langfuse():
    """
    Inicializa el cliente de Langfuse v4.
    Retorna el cliente o None si no esta configurado.
    """
    if not LANGFUSE_PUBLIC_KEY or not LANGFUSE_SECRET_KEY:
        print("[ADVERTENCIA] Langfuse no configurado. Las trazas no seran registradas.")
        return None
    try:
        from langfuse import Langfuse

        return Langfuse(
            public_key=LANGFUSE_PUBLIC_KEY,
            secret_key=LANGFUSE_SECRET_KEY,
            host=LANGFUSE_HOST,
        )
    except ImportError:
        print("[ADVERTENCIA] langfuse no instalado.")
        return None


def run_pipeline(
    original_path: str | Path,
    amendment_path: str | Path,
) -> ContractChangeOutput:
    """
    Ejecuta el pipeline completo de comparacion de contratos.

    Crea una jerarquia de spans en Langfuse:
        contract-analysis
        ├── parse_original_contract
        ├── parse_amendment_contract
        ├── contextualization_agent
        └── extraction_agent

    Args:
        original_path: Ruta a la imagen del contrato original.
        amendment_path: Ruta a la imagen de la enmienda.

    Returns:
        ContractChangeOutput validado por Pydantic.
    """
    original_path = validate_image_path(original_path)
    amendment_path = validate_image_path(amendment_path)

    langfuse = _init_langfuse()
    result: ContractChangeOutput | None = None

    if langfuse is not None:
        # ── Pipeline con trazabilidad Langfuse v4 ──
        with langfuse.start_as_current_observation(
            name="contract-analysis",
            as_type="span",
            input={
                "original_image": original_path.name,
                "amendment_image": amendment_path.name,
            },
        ) as root_obs:
            try:
                # Paso 1: Parsear contrato original
                print(f"\n[1/4] Parseando contrato original: {original_path.name}")
                with langfuse.start_as_current_observation(
                    name="parse_original_contract",
                    as_type="span",
                    input={"image_path": str(original_path), "model": "gpt-4o"},
                    metadata={"file_size_kb": original_path.stat().st_size // 1024},
                ) as span_orig:
                    original_text = parse_contract_image(original_path)
                    print(f"      Texto extraido: {len(original_text)} caracteres")
                    span_orig.update(
                        output={"extracted_text": original_text, "chars_extracted": len(original_text)},
                    )

                # Paso 2: Parsear enmienda
                print(f"\n[2/4] Parseando enmienda: {amendment_path.name}")
                with langfuse.start_as_current_observation(
                    name="parse_amendment_contract",
                    as_type="span",
                    input={"image_path": str(amendment_path), "model": "gpt-4o"},
                    metadata={"file_size_kb": amendment_path.stat().st_size // 1024},
                ) as span_amend:
                    amendment_text = parse_contract_image(amendment_path)
                    print(f"      Texto extraido: {len(amendment_text)} caracteres")
                    span_amend.update(
                        output={"extracted_text": amendment_text, "chars_extracted": len(amendment_text)},
                    )

                # Paso 3: Agente 1 - Contextualizacion
                print("\n[3/4] Ejecutando ContextualizationAgent...")
                with langfuse.start_as_current_observation(
                    name="contextualization_agent",
                    as_type="generation",
                    input={
                        "original_text": original_text,
                        "amendment_text": amendment_text,
                    },
                    metadata={"agent": "ContextualizationAgent", "model": "gpt-4o", "temperature": 0.1},
                ) as span_ctx:
                    contextual_map = contextualization_agent.run(original_text, amendment_text)
                    print(f"      Mapa contextual: {len(contextual_map)} caracteres")
                    span_ctx.update(
                        output={"contextual_map": contextual_map},
                    )

                # Paso 4: Agente 2 - Extraccion
                print("\n[4/4] Ejecutando ExtractionAgent...")
                with langfuse.start_as_current_observation(
                    name="extraction_agent",
                    as_type="generation",
                    input={
                        "original_text": original_text,
                        "amendment_text": amendment_text,
                        "contextual_map": contextual_map,
                    },
                    metadata={"agent": "ExtractionAgent", "model": "gpt-4o", "temperature": 0.0},
                ) as span_ext:
                    result = extraction_agent.run(original_text, amendment_text, contextual_map)
                    print(f"      Secciones modificadas: {len(result.sections_changed)}")
                    print(f"      Temas legales afectados: {len(result.topics_touched)}")
                    span_ext.update(
                        output={
                            "sections_changed": result.sections_changed,
                            "topics_touched": result.topics_touched,
                            "summary_of_the_change": result.summary_of_the_change,
                            "pydantic_validation": "ok",
                        },
                    )

                root_obs.update(
                    output={
                        "sections_changed": result.sections_changed,
                        "topics_touched": result.topics_touched,
                        "status": "success",
                    },
                )

            except Exception:
                root_obs.update(output={"status": "error"})
                raise

        langfuse.flush()

    else:
        # ── Pipeline sin trazabilidad ──
        print(f"\n[1/4] Parseando contrato original: {original_path.name}")
        original_text = parse_contract_image(original_path)
        print(f"      Texto extraido: {len(original_text)} caracteres")

        print(f"\n[2/4] Parseando enmienda: {amendment_path.name}")
        amendment_text = parse_contract_image(amendment_path)
        print(f"      Texto extraido: {len(amendment_text)} caracteres")

        print("\n[3/4] Ejecutando ContextualizationAgent...")
        contextual_map = contextualization_agent.run(original_text, amendment_text)
        print(f"      Mapa contextual: {len(contextual_map)} caracteres")

        print("\n[4/4] Ejecutando ExtractionAgent...")
        result = extraction_agent.run(original_text, amendment_text, contextual_map)
        print(f"      Secciones modificadas: {len(result.sections_changed)}")
        print(f"      Temas legales afectados: {len(result.topics_touched)}")

    return result


def save_output(result: ContractChangeOutput, original_path: Path, amendment_path: Path) -> Path:
    """Guarda el resultado en un archivo JSON en outputs/."""
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"analysis_{original_path.stem}_vs_{amendment_path.stem}_{timestamp}.json"
    output_path = OUTPUTS_DIR / filename

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "metadata": {
                    "original_contract": str(original_path),
                    "amendment_contract": str(amendment_path),
                    "analyzed_at": datetime.now().isoformat(),
                },
                "result": result.model_dump(),
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
    return output_path


def main() -> None:
    """Entry point CLI del pipeline."""
    if len(sys.argv) != 3:
        print("Uso: uv run python -m src.main <path_original> <path_enmienda>")
        print("Ejemplo:")
        print("  uv run python -m src.main data/test_contracts/pair1_original.png data/test_contracts/pair1_amendment.png")
        sys.exit(1)

    if not OPENAI_API_KEY:
        print("[ERROR] OPENAI_API_KEY no configurada. Verificar archivo .env")
        sys.exit(1)

    original_arg = sys.argv[1]
    amendment_arg = sys.argv[2]

    print("=" * 60)
    print("  LEGALMOVE — Comparacion de Contratos")
    print("=" * 60)
    print(f"  Original : {original_arg}")
    print(f"  Enmienda : {amendment_arg}")

    try:
        result = run_pipeline(original_arg, amendment_arg)
    except FileNotFoundError as exc:
        print(f"\n[ERROR] Archivo no encontrado: {exc}")
        sys.exit(1)
    except ValueError as exc:
        print(f"\n[ERROR] Entrada invalida: {exc}")
        sys.exit(1)
    except RuntimeError as exc:
        print(f"\n[ERROR] Error en el pipeline: {exc}")
        sys.exit(1)

    output_path = save_output(result, Path(original_arg), Path(amendment_arg))

    print("\n" + "=" * 60)
    print("  RESULTADO DEL ANALISIS")
    print("=" * 60)

    print("\nSECCIONES MODIFICADAS:")
    for section in result.sections_changed:
        print(f"  • {section}")

    print("\nTEMAS LEGALES AFECTADOS:")
    for topic in result.topics_touched:
        print(f"  • {topic}")

    print("\nRESUMEN DE CAMBIOS:")
    print(result.summary_of_the_change)

    print(f"\n[OK] Resultado guardado en: {output_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
