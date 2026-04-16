"""Configuracion central: rutas, modelos y variables de entorno."""

from pathlib import Path
import os

from dotenv import load_dotenv

_project_root = Path(__file__).resolve().parent.parent
load_dotenv(_project_root / ".env")

# Rutas
DATA_DIR = _project_root / "data"
TEST_CONTRACTS_DIR = DATA_DIR / "test_contracts"
OUTPUTS_DIR = _project_root / "outputs"

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
VISION_MODEL = "gpt-4o"
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o")

# Langfuse
LANGFUSE_PUBLIC_KEY = os.getenv("LANGFUSE_PUBLIC_KEY")
LANGFUSE_SECRET_KEY = os.getenv("LANGFUSE_SECRET_KEY")
LANGFUSE_HOST = os.getenv("LANGFUSE_HOST") or os.getenv("LANGFUSE_BASE_URL", "https://cloud.langfuse.com")

# Formatos de imagen soportados
SUPPORTED_IMAGE_FORMATS = {".jpg", ".jpeg", ".png"}

# Tokens maximos para el parsing de imagenes
VISION_MAX_TOKENS = 4096
