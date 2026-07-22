"""
LLM client (OpenAI-compatible).

Works with ANY OpenAI-compatible endpoint. Configured for OpenRouter by default
(free models, one key for many models). The API key lives ONLY on the backend
(loaded from .env) and never reaches the browser — this satisfies the 'secure
the LLM key' requirement in the brief.

Resilience built in:
- LLM_MODELS is a fallback list: if a model is gone/unavailable, try the next.
- retry-with-backoff on 429 rate-limit errors.
- tolerant JSON parsing for models that don't support strict JSON mode.

(File kept named gemini_client.py so existing imports don't change.)
"""

import json
import re
import time

from openai import OpenAI

from .config import LLM_API_KEY, LLM_BASE_URL, LLM_MODELS, MAX_RETRIES

_client = None


class RateLimited(Exception):
    """Raised when every model is rate-limited after all retries."""


def _get_client() -> OpenAI:
    global _client

    if not LLM_API_KEY:
        raise RuntimeError(
            "LLM_API_KEY is not set. Copy backend/.env.example "
            "to backend/.env and add your key. "
            "For OpenRouter (free), get one at "
            "https://openrouter.ai/keys"
        )

    if _client is None:
        _client = OpenAI(
            api_key=LLM_API_KEY,
            base_url=LLM_BASE_URL,
        )

    return _client


def _is_rate_limit(err: Exception) -> bool:
    msg = str(err).lower()

    return (
        "429" in msg
        or "rate limit" in msg
        or "quota" in msg
    )


def _is_model_unavailable(err: Exception) -> bool:
    """A model is gone, renamed, paid-only, or wrong type."""

    msg = str(err).lower()

    return (
        "404" in msg
        or "no endpoints" in msg
        or "unavailable" in msg
        or "not a valid model" in msg
        or "is an embedding model" in msg
        or "does not exist" in msg
    )


def _suggested_delay(err: Exception, attempt: int) -> float:
    match = re.search(
        r"try again in ([\d.]+)s",
        str(err),
        re.IGNORECASE,
    )

    if match:
        return float(match.group(1)) + 1.0

    return min(2 ** attempt, 20)


def _with_retry(fn):
    """Run fn(), retrying on 429s."""

    last_err = None

    for attempt in range(MAX_RETRIES + 1):
        try:
            return fn()

        except Exception as err:
            last_err = err

            if _is_rate_limit(err) and attempt < MAX_RETRIES:
                time.sleep(_suggested_delay(err, attempt))
                continue

            raise

    if last_err:
        raise last_err


def _try_models(call_with_model):
    """
    Try each configured model in order.

    If a model is unavailable (gone/renamed/paid), skip to the next.
    If a model is rate-limited even after retries, try the next.
    Any other error is raised immediately.
    """

    last_err = None
    any_rate_limited = False

    for model in LLM_MODELS:
        try:
            return _with_retry(
                lambda: call_with_model(model)
            )

        except Exception as err:
            last_err = err

            if _is_model_unavailable(err):
                continue

            if _is_rate_limit(err):
                any_rate_limited = True
                continue

            raise

    if any_rate_limited:
        raise RateLimited(str(last_err))

    if last_err:
        raise last_err

    raise RuntimeError(
        "No LLM models configured (LLM_MODEL is empty)."
    )


def _messages(
    system_instruction: str,
    user_prompt: str,
    json_mode: bool = False,
):
    system = system_instruction or ""

    if json_mode:
        system += (
            "\n\nRespond with a single valid JSON object only. "
            "No prose, no code fences."
        )

    return [
        {
            "role": "system",
            "content": system,
        },
        {
            "role": "user",
            "content": user_prompt,
        },
    ]


def _extract_json(text: str) -> dict:
    """
    Parse JSON even if the model wrapped it in prose
    or Markdown fences.
    """

    text = (text or "").strip()

    if text.startswith("```"):
        text = re.sub(
            r"^```[a-zA-Z]*\n?",
            "",
            text,
        )

        text = re.sub(
            r"\n?```$",
            "",
            text,
        ).strip()

    try:
        return json.loads(text)

    except Exception:
        match = re.search(
            r"\{.*\}",
            text,
            re.DOTALL,
        )

        if match:
            return json.loads(match.group(0))

        raise


def generate_json(
    system_instruction: str,
    user_prompt: str,
) -> dict:
    """Call the LLM and parse the response."""

    def call_with_model(model: str):
        client = _get_client()

        try:
            resp = client.chat.completions.create(
                model=model,
                messages=_messages(
                    system_instruction,
                    user_prompt,
                    json_mode=True,
                ),
                response_format={
                    "type": "json_object"
                },
            )

        except Exception as err:
            # Some models reject response_format.
            if (
                _is_rate_limit(err)
                or _is_model_unavailable(err)
            ):
                raise

            resp = client.chat.completions.create(
                model=model,
                messages=_messages(
                    system_instruction,
                    user_prompt,
                    json_mode=True,
                ),
            )

        return _extract_json(
            resp.choices[0].message.content
        )

    return _try_models(call_with_model)


def generate_text(
    system_instruction: str,
    user_prompt: str,
) -> str:
    def call_with_model(model: str):
        client = _get_client()

        resp = client.chat.completions.create(
            model=model,
            messages=_messages(
                system_instruction,
                user_prompt,
            ),
        )

        return resp.choices[0].message.content

    return _try_models(call_with_model)


def stream_text(
    system_instruction: str,
    user_prompt: str,
):
    """Yield text chunks as the LLM generates them."""

    def call_with_model(model: str):
        client = _get_client()

        return client.chat.completions.create(
            model=model,
            messages=_messages(
                system_instruction,
                user_prompt,
            ),
            stream=True,
        )

    stream = _try_models(call_with_model)

    for chunk in stream:
        if not chunk.choices:
            continue

        delta = chunk.choices[0].delta.content

        if delta:
            yield delta