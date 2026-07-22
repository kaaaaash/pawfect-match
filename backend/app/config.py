import os
from dotenv import load_dotenv

load_dotenv()

# --- LLM provider (OpenAI-compatible). Defaults to OpenRouter: free models. ---
# OpenRouter key: https://openrouter.ai/keys
# Browse free models ($0): https://openrouter.ai/models?max_price=0
LLM_API_KEY = os.getenv("LLM_API_KEY") or os.getenv("OPENROUTER_API_KEY", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://openrouter.ai/api/v1")

# LLM_MODEL can be a SINGLE model or a COMMA-SEPARATED fallback list. Free models
# come and go, so listing backups means the app keeps working if one disappears:
# it tries each in order until one responds.
LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "deepseek/deepseek-chat-v3-0324:free,"
    "qwen/qwen-2.5-72b-instruct:free,"
    "meta-llama/llama-3.1-8b-instruct:free",
)
LLM_MODELS = [m.strip() for m in LLM_MODEL.split(",") if m.strip()]

# How many times to retry on a 429 rate-limit before giving up.
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "2"))

# When True, if the AI is rate-limited the /match endpoint returns a sensible
# rule-based result instead of an error, so live demos never hard-fail.
DEMO_FALLBACK = os.getenv("DEMO_FALLBACK", "true").lower() in ("1", "true", "yes")

CORS_ORIGINS = [
    o.strip()
    for o in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
    if o.strip()
]