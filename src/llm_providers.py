"""LLM provider routing: local Ollama (Llama) vs Google Gemini (AI Studio API key) vs Gemini Web."""

from __future__ import annotations

import json
import logging
import re
import threading
import time
from contextvars import ContextVar, Token
from typing import Any, Literal

import httpx

from src.config import settings

logger = logging.getLogger(__name__)

Provider = Literal["ollama", "google", "gemini_web"]
VALID_PROVIDERS = frozenset({"ollama", "google", "gemini_web"})

_llm_provider: ContextVar[str] = ContextVar("llm_provider", default="ollama")

# Static fallback ordering when live /v1beta/models discovery is unavailable.
FALLBACK_INVESTMENT_MODELS: list[str] = [
    "gemini-pro-latest",
    "gemini-4-neon",
    "gemini-3.1-pro-preview",
    "gemini-2.5-pro",
    "gemini-3.8-flash",
    "gemini-flash-latest",
    "gemini-2.5-flash",
]

FALLBACK_DEEP_RESEARCH_MODELS: list[str] = [
    "deep-research-max-preview-04-2026",
    "deep-research-preview-04-2026",
    "deep-research-pro-preview-12-2025",
] + FALLBACK_INVESTMENT_MODELS

# Non-text / specialized models that should never be picked for equity research prose.
_EXCLUDED_MODEL_TOKENS = (
    "tts",
    "image",
    "imagen",
    "nano-banana",
    "embedding",
    "embed",
    "live",
    "audio",
    "transcribe",
    "translate",
    "robotics",
    "computer-use",
    "decision",
    "aqa",
    "veo",
    "gemma",
    "bison",
    "learnlm",
    "bisect",
)

_MODEL_CACHE_TTL_SECONDS = 900.0  # 15 minutes
_model_cache_lock = threading.Lock()
_model_cache_ts: float = 0.0
_model_cache_data: list[dict[str, Any]] = []


def normalize_provider(value: str | None) -> Provider:
    p = (value or "").strip().lower()
    if p in {"gemini_web", "gemini-web", "web", "gemini_web_pro"}:
        return "gemini_web"
    if p in {"gemini", "google_ai", "google-ai", "ai_studio", "google-auto"}:
        return "google"
    if p in {"llama", "local"}:
        return "ollama"
    if p in VALID_PROVIDERS:
        return p  # type: ignore[return-value]
    return "ollama"


def set_llm_provider(provider: str | None) -> Token:
    return _llm_provider.set(normalize_provider(provider))


def reset_llm_provider(token: Token) -> None:
    _llm_provider.reset(token)


def current_llm_provider() -> Provider:
    return normalize_provider(_llm_provider.get())


def google_api_key() -> str:
    return (settings.google_ai_api_key or "").strip()


def google_available() -> bool:
    return bool(google_api_key())


def ollama_available() -> bool:
    try:
        with httpx.Client(timeout=3.0) as client:
            r = client.get(f"{settings.ollama_base_url}/api/tags")
            return r.status_code == 200
    except Exception:  # noqa: BLE001
        return False


def provider_available(provider: str | None = None) -> bool:
    p = normalize_provider(provider or current_llm_provider())
    if p == "google":
        return google_available()
    if p == "gemini_web":
        from src.gemini_web_engine import is_web_profile_ready

        return is_web_profile_ready()
    return ollama_available()


def _strip_models_prefix(name: str) -> str:
    s = (name or "").strip()
    if s.startswith("models/"):
        return s[len("models/") :]
    return s


def discover_google_models(*, force_refresh: bool = False, timeout: float = 8.0) -> list[dict[str, Any]]:
    """Query Google Gemini /v1beta/models catalog with in-memory TTL caching."""
    global _model_cache_ts, _model_cache_data

    key = google_api_key()
    if not key:
        return []

    now = time.monotonic()
    with _model_cache_lock:
        if not force_refresh and _model_cache_data and (now - _model_cache_ts) < _MODEL_CACHE_TTL_SECONDS:
            return list(_model_cache_data)

    models: list[dict[str, Any]] = []
    try:
        url = "https://generativelanguage.googleapis.com/v1beta/models"
        params: dict[str, Any] = {"key": key, "pageSize": 100}
        with httpx.Client(timeout=timeout) as client:
            for _ in range(3):  # up to 3 pages
                r = client.get(url, params=params, headers={"x-goog-api-key": key})
                if r.status_code != 200:
                    logger.warning("Google model discovery HTTP %d: %s", r.status_code, (r.text or "")[:200])
                    break
                payload = r.json()
                models.extend(payload.get("models") or [])
                next_tok = payload.get("nextPageToken")
                if not next_tok:
                    break
                params["pageToken"] = next_tok
    except Exception as exc:  # noqa: BLE001
        logger.warning("Google model discovery failed: %s", exc)
        with _model_cache_lock:
            return list(_model_cache_data)

    if models:
        with _model_cache_lock:
            _model_cache_data = models
            _model_cache_ts = time.monotonic()

    return models


def _parse_model_version(model_id: str) -> float:
    """Extract numeric generation version from model IDs like gemini-4-neon, gemini-3.8-flash, gemini-2.5-pro."""
    m = re.search(r"gemini-(\d+(?:\.\d+)?)", model_id.lower())
    if m:
        try:
            return float(m.group(1))
        except ValueError:
            pass
    return 0.0


def _parse_preview_date_bonus(model_id: str) -> float:
    """Extract recency bonus from preview tags like 04-2026 or 12-2025."""
    m = re.search(r"(0?[1-9]|1[0-2])-(20\d{2})", model_id)
    if m:
        month, year = int(m.group(1)), int(m.group(2))
        return (year - 2024) * 12.0 + month
    return 0.0


def score_google_model_for_investment(
    model_info: dict[str, Any],
    *,
    prefer_deep_research: bool = False,
) -> float:
    """Score a Google /v1beta/models entry for institutional equity & investment analysis.

    Returns a negative value (-1.0) for incompatible/non-text models.
    Higher score = better suited for deep financial reasoning, SEC 10-K synthesis, and long-form memos.
    """
    raw_name = str(model_info.get("name") or "")
    model_id = _strip_models_prefix(raw_name).lower()
    if not model_id:
        return -1.0

    # Must be a Gemini or Deep Research text model
    if not ("gemini" in model_id or "deep-research" in model_id or "deep_research" in model_id):
        return -1.0

    # Exclude non-text, audio, image, live, embedding, robotics, etc.
    for bad in _EXCLUDED_MODEL_TOKENS:
        if bad in model_id:
            return -1.0

    methods = model_info.get("supportedGenerationMethods") or []
    is_deep = is_deep_research_model(model_id)
    if methods and "generateContent" not in methods and not is_deep:
        return -1.0

    score = 0.0

    # Deep Research models
    if is_deep:
        if prefer_deep_research:
            score += 220.0
            if "max" in model_id:
                score += 25.0
            elif "pro" in model_id:
                score += 15.0
            score += _parse_preview_date_bonus(model_id) * 0.5
        else:
            # For standard single-turn investment calls (planner, critique, memo sections),
            # prefer flagship reasoning generateContent models over long-polling deep-research agents.
            score += 10.0
        return score

    # Base generation version score (e.g., 4.0 -> 120, 3.8 -> 114, 3.1 -> 93, 2.5 -> 75)
    version = _parse_model_version(model_id)
    if version > 0:
        score += version * 30.0
    elif "pro-latest" in model_id:
        score += 118.0
    elif "flash-latest" in model_id:
        score += 95.0
    elif "helium" in model_id:
        score += 90.0
    else:
        score += 50.0

    # Tier bonuses tailored for rigorous investment analysis (reasoning depth > raw speed)
    if "ultra" in model_id or "max" in model_id:
        score += 36.0
    elif "neon" in model_id:
        # Gemini 4 Neon = flagship deep analysis tier (65K output + thinking)
        score += 34.0
    elif "pro" in model_id:
        score += 30.0
    elif "hydrogen" in model_id:
        score += 26.0
    elif "helium" in model_id:
        score += 18.0
    elif "carbon" in model_id or "argon" in model_id:
        score += 20.0
    elif "omni" in model_id:
        score += 4.0
    elif "flash" in model_id:
        score += 12.0

    # Thinking capability & large context/output windows are critical for 10-K filings & long memos
    if model_info.get("thinking") is True:
        score += 20.0

    in_limit = int(model_info.get("inputTokenLimit") or 0)
    if in_limit >= 1_000_000:
        score += 12.0
    elif in_limit >= 200_000:
        score += 6.0

    out_limit = int(model_info.get("outputTokenLimit") or 0)
    if out_limit >= 65_536:
        score += 12.0
    elif out_limit >= 32_768:
        score += 6.0

    # Slight penalties for specialized / lightweight variants
    if "lite" in model_id:
        score -= 22.0
    if "customtools" in model_id:
        score -= 12.0
    if "exp" in model_id:
        score -= 5.0
    if "preview" in model_id and version < 3.0:
        score -= 6.0

    return round(score, 2)


def rank_google_models_for_investment(
    *,
    task: str = "investment_analysis",
    force_refresh: bool = False,
) -> list[str]:
    """Return available Google Gemini models ranked best-to-good for investment analysis."""
    prefer_deep = task == "deep_research"
    discovered = discover_google_models(force_refresh=force_refresh)

    scored: list[tuple[float, str]] = []
    seen: set[str] = set()
    for info in discovered:
        s = score_google_model_for_investment(info, prefer_deep_research=prefer_deep)
        if s <= 0:
            continue
        mid = _strip_models_prefix(str(info.get("name") or ""))
        if mid and mid not in seen:
            seen.add(mid)
            scored.append((s, mid))

    scored.sort(key=lambda item: (-item[0], item[1]))
    ranked = [mid for _, mid in scored]

    # Append static fallback models not already present so we always have resilient fallbacks.
    fallbacks = FALLBACK_DEEP_RESEARCH_MODELS if prefer_deep else FALLBACK_INVESTMENT_MODELS
    for fb in fallbacks:
        if fb not in seen:
            seen.add(fb)
            ranked.append(fb)

    return ranked


def select_best_google_model(
    *,
    task: str = "investment_analysis",
    force_refresh: bool = False,
) -> str:
    """Pick the single best currently available Google Gemini model for investment analysis."""
    ranked = rank_google_models_for_investment(task=task, force_refresh=force_refresh)
    return ranked[0] if ranked else "gemini-pro-latest"


def resolve_configured_google_model(*, task: str = "investment_analysis") -> str:
    """Resolve settings.google_ai_model, auto-picking the best investment model when set to 'auto'."""
    cfg = (settings.google_ai_model or "").strip()
    if not cfg or cfg.lower() in {"auto", "best", "google-auto"}:
        if google_available():
            return select_best_google_model(task=task)
        return "auto"
    return cfg


def provider_status() -> dict[str, Any]:
    g_ok = google_available()
    resolved_model = resolve_configured_google_model() if g_ok else settings.google_ai_model
    return {
        "ollama_up": ollama_available(),
        "ollama_model": settings.ollama_model,
        "google_configured": g_ok,
        "google_model": resolved_model,
        "default_provider": normalize_provider(settings.default_llm_provider),
        "active_provider": current_llm_provider(),
    }


def _generate_ollama(prompt: str, system_instruction: str | None = None, model: str | None = None) -> str:
    from src.job_control import (
        JobCancelled,
        check_cancelled,
        is_cancelled,
        register_http_client,
        unregister_http_client,
    )

    check_cancelled()
    url = f"{settings.ollama_base_url}/api/generate"
    payload: dict[str, Any] = {
        "model": model or settings.ollama_model,
        "prompt": prompt,
        "stream": True,
        "options": {"temperature": 0.2},
    }
    if system_instruction:
        payload["system"] = system_instruction.strip()
    chunks: list[str] = []
    with httpx.Client(timeout=180.0) as client:
        register_http_client(client)
        try:
            with client.stream("POST", url, json=payload) as r:
                r.raise_for_status()
                for line in r.iter_lines():
                    if is_cancelled():
                        raise JobCancelled()
                    if not line:
                        continue
                    try:
                        data = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    piece = data.get("response") or ""
                    if piece:
                        chunks.append(piece)
                    if data.get("done"):
                        break
        except httpx.HTTPError as exc:
            if is_cancelled():
                raise JobCancelled() from exc
            raise
        finally:
            unregister_http_client(client)
    return "".join(chunks).strip()


def is_deep_research_model(model: str | None) -> bool:
    """Check if the model identifier targets a Google Deep Research agent/model."""
    m = (model or "").strip().lower()
    return "deep-research" in m or "deep_research" in m


def _extract_interactions_output(poll_data: dict[str, Any]) -> str:
    """Extract final report text from Google Interactions API responses (supports outputs, steps, output_text)."""
    output_texts: list[str] = []

    # Format 1: steps array (classic Interactions schema)
    steps = poll_data.get("steps") or []
    for step in steps:
        if not isinstance(step, dict):
            continue
        stype = step.get("type") or ""
        if stype == "user_input":
            continue
        content = step.get("content") or []
        if isinstance(content, list):
            for item in content:
                if isinstance(item, dict) and item.get("text"):
                    output_texts.append(str(item["text"]).strip())
        elif isinstance(content, str) and content.strip():
            output_texts.append(content.strip())

    # Format 2: outputs array (newer Interactions schema)
    if not output_texts:
        outputs = poll_data.get("outputs") or []
        if isinstance(outputs, list):
            for out in outputs:
                if isinstance(out, dict):
                    txt = out.get("text")
                    if txt:
                        output_texts.append(str(txt).strip())
                    else:
                        parts = out.get("parts") or out.get("content") or []
                        if isinstance(parts, list):
                            for p in parts:
                                if isinstance(p, dict) and p.get("text"):
                                    output_texts.append(str(p["text"]).strip())
                elif isinstance(out, str) and out.strip():
                    output_texts.append(out.strip())

    # Format 3: direct fallback fields
    if not output_texts:
        fallback = poll_data.get("output_text") or poll_data.get("output") or ""
        if fallback:
            output_texts.append(str(fallback).strip())

    return "\n\n".join(t for t in output_texts if t).strip()


def _generate_google_interactions(
    prompt: str,
    system_instruction: str | None = None,
    model: str | None = None,
    max_wait_seconds: float = 900.0,
    poll_interval_seconds: float = 3.0,
) -> str:
    """Generate research report using Google AI Studio Interactions API for agentic deep-research models."""
    from src.job_control import (
        JobCancelled,
        check_cancelled,
        is_cancelled,
        register_http_client,
        unregister_http_client,
    )

    check_cancelled()
    key = google_api_key()
    if not key:
        raise RuntimeError("GOOGLE_AI_API_KEY (or GEMINI_API_KEY) is not set")

    agent_name = (model or "deep-research-preview-04-2026").strip()
    if system_instruction and system_instruction.strip():
        full_input = f"# ANALYTICAL MANDATE & SPECIALIZED PERSONA:\n{system_instruction.strip()}\n\n---\n\n{prompt.strip()}"
    else:
        full_input = prompt.strip()

    base_url = "https://generativelanguage.googleapis.com/v1beta/interactions"
    create_payload: dict[str, Any] = {
        "agent": agent_name,
        "input": full_input,
        "background": True,
    }

    create_timeout = 30.0
    poll_timeout = 30.0

    with httpx.Client(timeout=create_timeout) as client:
        register_http_client(client)
        try:
            r = client.post(
                base_url,
                params={"key": key},
                headers={"Content-Type": "application/json", "x-goog-api-key": key},
                json=create_payload,
            )
        except httpx.HTTPError as exc:
            if is_cancelled():
                raise JobCancelled() from exc
            raise
        finally:
            unregister_http_client(client)

    if is_cancelled():
        raise JobCancelled()

    if r.status_code >= 400:
        detail = (r.text or "")[:600]
        raise RuntimeError(f"Google Deep Research create error HTTP {r.status_code}: {detail}")

    data = r.json()
    interaction_id = data.get("id")
    if not interaction_id:
        raise RuntimeError(f"Google Deep Research did not return an interaction ID: {str(data)[:300]}")

    logger.info("Google Deep Research interaction %s initiated for agent %s", interaction_id, agent_name)

    start_time = time.monotonic()

    while True:
        check_cancelled()
        elapsed = time.monotonic() - start_time
        if elapsed > max_wait_seconds:
            raise TimeoutError(f"Google Deep Research timed out after {int(elapsed)} seconds (interaction {interaction_id})")

        time.sleep(poll_interval_seconds)
        check_cancelled()

        with httpx.Client(timeout=poll_timeout) as client:
            register_http_client(client)
            try:
                poll_r = client.get(
                    f"{base_url}/{interaction_id}",
                    params={"key": key},
                    headers={"x-goog-api-key": key},
                )
            except httpx.HTTPError as exc:
                if is_cancelled():
                    raise JobCancelled() from exc
                logger.warning("Polling error for interaction %s (will retry): %s", interaction_id, exc)
                continue
            finally:
                unregister_http_client(client)

        if is_cancelled():
            raise JobCancelled()

        if poll_r.status_code >= 400:
            logger.warning("HTTP %d when polling interaction %s (will retry): %s", poll_r.status_code, interaction_id, poll_r.text[:200])
            continue

        poll_data = poll_r.json()
        status = (poll_data.get("status") or "").lower()

        if status == "completed":
            final_text = _extract_interactions_output(poll_data)
            if not final_text:
                raise RuntimeError(f"Google Deep Research completed with empty text: {str(poll_data)[:300]}")
            return final_text

        if status in ("failed", "cancelled", "error"):
            err_msg = poll_data.get("error") or poll_data.get("message") or f"Status: {status}"
            raise RuntimeError(f"Google Deep Research {status}: {err_msg}")

        logger.debug("Deep Research %s in progress (elapsed %.1fs)", interaction_id, elapsed)


def _generate_google_content(
    prompt: str,
    *,
    key: str,
    model_name: str,
    system_instruction: str | None = None,
) -> str:
    """Invoke standard Google Gemini generateContent endpoint for a single model."""
    from src.job_control import JobCancelled, check_cancelled, is_cancelled, register_http_client, unregister_http_client

    check_cancelled()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
    payload: dict[str, Any] = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.2},
    }
    if system_instruction:
        payload["system_instruction"] = {
            "parts": [{"text": system_instruction.strip()}]
        }
    with httpx.Client(timeout=180.0) as client:
        register_http_client(client)
        try:
            r = client.post(
                url,
                params={"key": key},
                headers={"Content-Type": "application/json", "x-goog-api-key": key},
                json=payload,
            )
        except httpx.HTTPError as exc:
            if is_cancelled():
                raise JobCancelled() from exc
            raise
        finally:
            unregister_http_client(client)
    if is_cancelled():
        raise JobCancelled()
    if r.status_code >= 400:
        detail = (r.text or "")[:500]
        raise RuntimeError(f"Google AI HTTP {r.status_code} ({model_name}): {detail}")
    data = r.json()
    cands = data.get("candidates") or []
    if not cands:
        raise RuntimeError(f"Google AI empty candidates ({model_name}): {str(data)[:300]}")
    parts = ((cands[0].get("content") or {}).get("parts")) or []
    texts = [p.get("text") or "" for p in parts if isinstance(p, dict)]
    out = "\n".join(t for t in texts if t).strip()
    if not out:
        raise RuntimeError(f"Google AI returned empty text ({model_name})")
    return out


def _is_retryable_model_error(err: Exception) -> bool:
    """True when an error indicates the chosen model is retired, unavailable, rate-limited, or incompatible."""
    msg = str(err)
    return any(
        marker in msg
        for marker in (
            "HTTP 404",
            "HTTP 429",
            "HTTP 400",
            "HTTP 503",
            "not found",
            "is not supported for generateContent",
            "RESOURCE_EXHAUSTED",
        )
    )


def _generate_google(prompt: str, system_instruction: str | None = None, model: str | None = None) -> str:
    from src.job_control import check_cancelled

    check_cancelled()
    key = google_api_key()
    if not key:
        raise RuntimeError("GOOGLE_AI_API_KEY (or GEMINI_API_KEY) is not set")

    requested = (model or "").strip()
    cfg_model = (settings.google_ai_model or "").strip()

    use_auto = requested.lower() in {"", "auto", "best", "google-auto"}
    if use_auto and cfg_model and cfg_model.lower() not in {"auto", "best", "google-auto"}:
        requested = cfg_model
        use_auto = False

    task = "deep_research" if is_deep_research_model(requested) else "investment_analysis"
    ranked = rank_google_models_for_investment(task=task)

    candidates: list[str] = []
    if not use_auto and requested:
        candidates.append(requested)
    for m in ranked:
        if m not in candidates:
            candidates.append(m)

    # Cap fallback attempts so we don't loop forever on a completely exhausted API key.
    max_candidates = min(len(candidates), 4)
    last_exc: Exception | None = None

    for idx, candidate in enumerate(candidates[:max_candidates]):
        check_cancelled()
        try:
            if is_deep_research_model(candidate):
                try:
                    return _generate_google_interactions(
                        prompt,
                        system_instruction=system_instruction,
                        model=candidate,
                    )
                except Exception as exc:  # noqa: BLE001
                    if "HTTP 400" in str(exc) or "HTTP 404" in str(exc):
                        logger.warning(
                            "Interactions API rejected %s (%s); trying generateContent directly",
                            candidate,
                            str(exc)[:180],
                        )
                        return _generate_google_content(
                            prompt,
                            key=key,
                            model_name=candidate,
                            system_instruction=system_instruction,
                        )
                    raise
            return _generate_google_content(
                prompt,
                key=key,
                model_name=candidate,
                system_instruction=system_instruction,
            )
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if idx + 1 < max_candidates and _is_retryable_model_error(exc):
                logger.warning(
                    "Google model %s failed (%s); falling back to %s",
                    candidate,
                    str(exc)[:200],
                    candidates[idx + 1],
                )
                continue
            raise

    assert last_exc is not None
    raise last_exc


def generate(
    prompt: str,
    provider: str | None = None,
    system_instruction: str | None = None,
    model: str | None = None,
) -> str:
    """Generate text with the active (or explicit) provider, supporting custom system_instruction."""
    from src.job_control import check_cancelled

    check_cancelled()
    p = normalize_provider(provider or current_llm_provider())
    if p == "google":
        return _generate_google(prompt, system_instruction=system_instruction, model=model)
    return _generate_ollama(prompt, system_instruction=system_instruction, model=model)


def model_label(provider: str | None = None) -> str:
    p = normalize_provider(provider or current_llm_provider())
    if p == "google":
        return resolve_configured_google_model()
    if p == "gemini_web":
        return "gemini-web-pro (Auto Best)"
    return settings.ollama_model
