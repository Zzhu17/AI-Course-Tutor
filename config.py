import os
from pathlib import Path


def load_env_file(path=".env"):
    env_path = Path(path)
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env_file()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/v1")
CHAT_MODELS = [model.strip() for model in os.getenv("CHAT_MODELS", "llama3.2,qwen2.5:7b,phi3").split(",")]
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", CHAT_MODELS[0])
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
TOP_K = int(os.getenv("TOP_K", "3"))
LOW_CONFIDENCE_THRESHOLD = float(os.getenv("LOW_CONFIDENCE_THRESHOLD", "0.45"))
RAG_INDEX_PATH = Path(os.getenv("RAG_INDEX_PATH", "rag_index.json"))
COURSE_MATERIALS_DIR = Path(os.getenv("COURSE_MATERIALS_DIR", "course_materials"))
VECTOR_BACKEND = os.getenv("VECTOR_BACKEND", "json")
CHROMA_PATH = Path(os.getenv("CHROMA_PATH", "chroma_store"))
ENABLE_ADAPTER_MODEL = os.getenv("ENABLE_ADAPTER_MODEL", "false").lower() == "true"
ADAPTER_MODEL_NAME = os.getenv("ADAPTER_MODEL_NAME", "fine-tuned-adapter")
FINETUNED_BASE_MODEL = os.getenv("FINETUNED_BASE_MODEL", "Qwen/Qwen2.5-1.5B-Instruct")
FINETUNED_ADAPTER_PATH = os.getenv("FINETUNED_ADAPTER_PATH", "fine_tuning/outputs/course-tutor-qwen-lora")
GRADIO_SHARE = os.getenv("GRADIO_SHARE", "false").lower() == "true"

if ENABLE_ADAPTER_MODEL and ADAPTER_MODEL_NAME not in CHAT_MODELS:
    CHAT_MODELS.append(ADAPTER_MODEL_NAME)
