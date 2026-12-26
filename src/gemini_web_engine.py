"""Gemini Web Browser Automation Engine using Playwright and Google Chrome.

Automates custom Gems or deep institutional analysis directly on gemini.google.com
using the user's active Google AI Pro (Gemini Advanced) consumer subscription.
Dynamically inspects the live Gemini Web model picker and selects the best unlocked
reasoning/analysis model available for investment analysis on every run.
"""

from __future__ import annotations

import json
import logging
import re
import time
from pathlib import Path
from typing import Any, Callable

from src.config import ROOT_DIR

logger = logging.getLogger(__name__)

GEMINI_PROFILE_DIR = ROOT_DIR / "data" / "gemini_web_profile"
GEM_MAPPING_FILE = ROOT_DIR / "data" / "gemini_web_gems.json"

ProgressCb = Callable[[str, str], None]
ThinkCb = Callable[[str, str], None]
ModelCb = Callable[[str], None]

_DISALLOWED_PICKER_TOKENS = (
    "prompt_suggestion",
    "guided_learning",
    "send message",
    "dictate",
    "dismiss",
    "copy",
    "upload",
    "select tools",
    "new chat",
    "search chats",
    "open sidebar",
    "share",
)

_LOCKED_OR_UPSELL_TOKENS = (
    "upsell",
    "upgrade",
    "subscribe",
    "unlock",
    "get ultra",
    "try ultra",
)

_GEMINI_ERROR_PHRASES = (
    "I encountered an error doing what you asked",
    "I seem to be encountering an error",
    "Sorry, something went wrong",
    "I'm having a hard time fulfilling your request",
    "Something went wrong and I couldn't",
    "Can't reach Gemini",
    "You've reached your limit",
)


def _noop_progress(stage: str, message: str) -> None:
    logger.info("[%s] %s", stage, message)


def _noop_think(kind: str, message: str) -> None:
    logger.info("think/%s: %s", kind, message)


def load_web_gem_mappings() -> dict[str, str]:
    """Load cached Gem ID -> gemini.google.com URL mappings."""
    if GEM_MAPPING_FILE.is_file():
        try:
            return json.loads(GEM_MAPPING_FILE.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            logger.warning("Could not read %s: %s", GEM_MAPPING_FILE, exc)
    return {}


def save_web_gem_mappings(mapping: dict[str, str]) -> None:
    """Save Gem ID -> gemini.google.com URL mappings."""
    GEM_MAPPING_FILE.parent.mkdir(parents=True, exist_ok=True)
    GEM_MAPPING_FILE.write_text(json.dumps(mapping, indent=2), encoding="utf-8")


def is_web_profile_ready() -> bool:
    """Check if the user data profile directory exists."""
    return GEMINI_PROFILE_DIR.is_dir()


def _clean_option_label(raw_text: str) -> str:
    """Convert raw menu-item text (often containing icon tokens like check_small) into a clean label."""
    parts = [p.strip() for p in re.split(r"[\n|]+", raw_text or "") if p.strip()]
    cleaned = [
        p
        for p in parts
        if p.lower() not in {"check_small", "check", "lock", "new", "beta", "keyboard_arrow_down"}
    ]
    return " · ".join(cleaned) if cleaned else (raw_text or "").strip()


def score_web_model_option(option: dict[str, Any]) -> float:
    """Score a Gemini Web mode-picker option for deep institutional investment analysis.

    Returns -1.0 for locked, upsell, disabled, or non-chat options so they are never clicked.
    Higher score = stronger reasoning/analysis capability for equity research.
    """
    if option.get("disabled"):
        return -1.0

    raw_text = str(option.get("text") or "")
    aria = str(option.get("aria") or "")
    testid = str(option.get("testid") or "")
    # Normalize pipe/newline separators to spaces for phrase matching (e.g. "Deeper | analysis" -> "deeper analysis")
    normalized_text = re.sub(r"[\s|]+", " ", raw_text).strip()
    combined = f"{normalized_text} {aria} {testid}".lower()

    if not combined.strip():
        return -1.0

    # Reject locked / upsell / subscription-gated options (e.g. Ultra upsell items with lock icon)
    if any(tok in combined for tok in _LOCKED_OR_UPSELL_TOKENS):
        return -1.0
    if re.search(r"(^|[\s|])lock([\s|]|$)", raw_text.lower()):
        return -1.0

    # Reject non-text / suggestion / media options
    if any(bad in combined for bad in ("prompt_suggestion", "guided_learning", "imagen", "veo", "create image", "create video")):
        return -1.0

    score = 50.0

    # Strongest signals for deep financial / institutional investment analysis
    if "deeper analysis" in combined or "deep analysis" in combined:
        score += 65.0
    if "deep research" in combined:
        score += 60.0
    if "advanced reasoning" in combined or "complex work" in combined:
        score += 50.0
    elif "reasoning" in combined or "thinking" in combined:
        score += 45.0

    # Model tier signals (word-boundary checks so "pro" NEVER matches "prompt" or "product")
    if re.search(r"\b(ultra|max)\b", combined):
        score += 40.0
    if re.search(r"\bneon\b", combined):
        score += 35.0
    if re.search(r"\bpro\b", combined):
        score += 32.0
    if re.search(r"\b(hydrogen|carbon|argon)\b", combined):
        score += 28.0

    # Dynamic version bonus (e.g., 4.5 > 4.0 > 3.5 > 3.1 > 2.5)
    ver_match = re.search(r"\b([2-9](?:\.\d+)?)\b", raw_text)
    if ver_match:
        try:
            ver = float(ver_match.group(1))
            if ver <= 20.0:
                score += ver * 8.0
        except ValueError:
            pass

    # Balanced fallback if no deeper-analysis / Pro / Thinking mode is unlocked
    if re.search(r"\bauto\b", combined) or "adapts to your needs" in combined:
        score += 15.0

    # Deprioritize speed-first / lightweight / everyday tiers for deep equity research
    if "everyday" in combined:
        score -= 15.0
    if re.search(r"\bhelium\b", combined):
        score -= 10.0
    if re.search(r"\b(fast|flash|quick)\b", combined):
        score -= 18.0
    if re.search(r"\b(lite|mini)\b", combined):
        score -= 25.0

    return round(score, 2)


def _find_real_mode_picker(page: Any) -> Any | None:
    """Locate ONLY the real Gemini Web model/mode picker button (never prompt suggestions)."""
    picker_selectors = [
        "[data-test-id='bard-mode-menu-button']",
        "bard-mode-switcher button",
        "button[aria-label^='Selected model' i]",
        "button[aria-label*='mode picker' i]",
        "button[aria-label*='Switch model' i]",
        "button[aria-label*='Choose model' i]",
        "form button[aria-haspopup='menu']",
        "form button[aria-haspopup='listbox']",
    ]
    for sel in picker_selectors:
        loc = page.locator(sel)
        count = loc.count()
        for idx in range(min(count, 4)):
            cand = loc.nth(idx)
            try:
                if not cand.is_visible():
                    continue
                txt = (cand.inner_text() or "").strip()
                aria = (cand.get_attribute("aria-label") or "").strip()
                combined = f"{txt} {aria}".lower()
                if any(bad in combined for bad in _DISALLOWED_PICKER_TOKENS):
                    continue
                return cand
            except Exception:
                continue
    return None


def _select_best_investment_web_model(page: Any, think: ThinkCb) -> str:
    """Inspect all unlocked models in the Gemini Web mode picker and pick the best one for investment analysis."""
    picker = _find_real_mode_picker(page)
    if picker is None:
        logger.debug("Gemini Web mode picker button not found; keeping active default model.")
        return "Gemini Web (Active Default)"

    current_aria = (picker.get_attribute("aria-label") or "").strip()
    current_text = _clean_option_label(picker.inner_text() or "")
    current_label = current_aria.replace("Selected model:", "").strip() or current_text or "Auto"

    try:
        picker.click()
        page.wait_for_timeout(1000)

        options: list[dict[str, Any]] = page.evaluate(
            r"""() => {
                const sels = [
                    '[role="menuitemradio"]',
                    '[role="option"]',
                    '[role="menuitem"]',
                    '.mat-mdc-menu-item',
                    '.cdk-overlay-pane [data-test-id^="bard-mode-option"]'
                ].join(', ');
                const seen = new Set();
                const out = [];
                for (const el of document.querySelectorAll(sels)) {
                    if (seen.has(el)) continue;
                    if (el.offsetParent === null) continue;
                    seen.add(el);
                    out.push({
                        index: out.length,
                        role: el.getAttribute('role') || '',
                        aria: el.getAttribute('aria-label') || '',
                        testid: el.getAttribute('data-test-id') || '',
                        disabled: !!el.disabled || el.getAttribute('aria-disabled') === 'true',
                        checked: el.getAttribute('aria-checked') === 'true' || el.getAttribute('aria-selected') === 'true',
                        text: (el.innerText || '').trim().replace(/\n+/g, ' | ').replace(/[ \t]+/g, ' ').slice(0, 220),
                    });
                }
                return out;
            }"""
        )

        if not options:
            page.keyboard.press("Escape")
            return current_label

        scored: list[tuple[float, dict[str, Any]]] = []
        for opt in options:
            sc = score_web_model_option(opt)
            if sc > 0:
                scored.append((sc, opt))

        if not scored:
            page.keyboard.press("Escape")
            return current_label

        scored.sort(key=lambda item: (-item[0], item[1]["index"]))
        best_score, best_opt = scored[0]
        best_label = _clean_option_label(best_opt.get("text") or "") or best_opt.get("testid") or "Best Model"

        available_summary = ", ".join(
            f"{_clean_option_label(o.get('text') or '')} ({s:.0f})" for s, o in scored[:5]
        )
        logger.info("Gemini Web unlocked models ranked for investment analysis: %s", available_summary)

        if best_opt.get("checked"):
            page.keyboard.press("Escape")
            think("think", f"Gemini Web already using best available investment analysis model: {best_label}.")
            return best_label

        # Click the winning option safely by data-test-id or exact text index
        clicked = False
        best_testid = best_opt.get("testid") or ""
        if best_testid:
            opt_loc = page.locator(f"[data-test-id='{best_testid}']").first
            if opt_loc.count() > 0 and opt_loc.is_visible():
                opt_loc.click()
                clicked = True

        if not clicked:
            opt_idx = best_opt["index"]
            clicked = bool(
                page.evaluate(
                    r"""(targetIdx) => {
                        const sels = [
                            '[role="menuitemradio"]',
                            '[role="option"]',
                            '[role="menuitem"]',
                            '.mat-mdc-menu-item',
                            '.cdk-overlay-pane [data-test-id^="bard-mode-option"]'
                        ].join(', ');
                        const seen = new Set();
                        const visible = [];
                        for (const el of document.querySelectorAll(sels)) {
                            if (seen.has(el) || el.offsetParent === null) continue;
                            seen.add(el);
                            visible.push(el);
                        }
                        if (visible[targetIdx]) {
                            visible[targetIdx].click();
                            return true;
                        }
                        return false;
                    }""",
                    opt_idx,
                )
            )

        page.wait_for_timeout(1000)
        if clicked:
            think(
                "think",
                f"Selected best available Gemini Web model for investment analysis: {best_label} (score {best_score:.0f}; candidates: {available_summary}).",
            )
            return best_label

        page.keyboard.press("Escape")
        return current_label
    except Exception as exc:  # noqa: BLE001
        logger.warning("Gemini Web mode picker selection error (continuing with %s): %s", current_label, exc)
        try:
            page.keyboard.press("Escape")
        except Exception:
            pass
        return current_label


def _insert_prompt_cleanly(page: Any, editor: Any, full_input: str) -> None:
    """Insert multi-line prompt into Gemini's editor without scrambling newlines."""
    editor.click()
    page.wait_for_timeout(300)

    # Clear any stray draft text first
    page.keyboard.press("Control+A")
    page.keyboard.press("Backspace")
    page.wait_for_timeout(200)

    # Strategy 1: Synthetic ClipboardEvent paste (preserves exact order in Lexical/React & Quill)
    try:
        page.evaluate(
            r"""(text) => {
                const el = document.querySelector('[data-test-id="prompt-input"], .ql-editor, [role="textbox"][contenteditable="true"], [contenteditable="true"], textarea');
                if (!el) return false;
                el.focus();
                const dt = new DataTransfer();
                dt.setData('text/plain', text);
                const evt = new ClipboardEvent('paste', {
                    bubbles: true,
                    cancelable: true,
                    clipboardData: dt,
                });
                el.dispatchEvent(evt);
                return true;
            }""",
            full_input,
        )
        page.wait_for_timeout(800)
    except Exception as exc:  # noqa: BLE001
        logger.debug("Synthetic paste event failed: %s", exc)

    inserted_len = len((editor.inner_text() or "").strip())
    min_expected = min(max(len(full_input) // 3, 50), 300)

    # Strategy 2: Playwright fill() fallback
    if inserted_len < min_expected:
        try:
            editor.click()
            page.keyboard.press("Control+A")
            page.keyboard.press("Backspace")
            editor.fill(full_input)
            page.wait_for_timeout(800)
            inserted_len = len((editor.inner_text() or "").strip())
        except Exception as exc:  # noqa: BLE001
            logger.debug("editor.fill fallback failed: %s", exc)

    # Strategy 3: keyboard.insert_text fallback (last resort)
    if inserted_len < min_expected:
        editor.click()
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        page.keyboard.insert_text(full_input)
        page.wait_for_timeout(800)
        inserted_len = len((editor.inner_text() or "").strip())

    if inserted_len < min_expected:
        raise RuntimeError(
            f"Failed to populate Gemini Web prompt input (inserted {inserted_len} chars of {len(full_input)})."
        )


def _extract_latest_response_js() -> str:
    """JS helper that inspects both new StyleX/React and legacy Angular Gemini Web response DOMs."""
    return r"""(initialCount) => {
        const errorPhrases = [
            "I encountered an error doing what you asked",
            "I seem to be encountering an error",
            "Sorry, something went wrong",
            "I'm having a hard time fulfilling your request",
            "Something went wrong and I couldn't",
            "Can't reach Gemini",
            "You've reached your limit"
        ];

        const stopBtn = document.querySelector(
            'button[aria-label*="Stop response" i], button[aria-label*="Stop generating" i], button[aria-label="Stop" i], [data-test-id="stop-button"]'
        );
        const hasStop = !!(stopBtn && stopBtn.offsetParent !== null);

        // Priority 1: New Gemini Web DOM (section[data-test-id="model-response"])
        // Priority 2: Legacy Angular DOM (model-response, message-content)
        let containers = Array.from(document.querySelectorAll('[data-test-id="model-response"]'));
        let mode = 'new';
        if (containers.length === 0) {
            containers = Array.from(document.querySelectorAll('model-response, message-content, .model-response-text'));
            mode = 'legacy';
        }

        const respCount = containers.length;
        let hasNewResp = respCount > initialCount;
        let targetEl = hasNewResp ? containers[containers.length - 1] : null;

        // Priority 3: Deep Research immersive panel (if opened)
        const drPanel = document.querySelector('deep-research-immersive-panel');
        if (drPanel) {
            const drContent = drPanel.querySelector('.markdown-main-panel, .markdown, .response-container-content');
            if (drContent && (drContent.innerText || '').trim().length > 200) {
                targetEl = drContent;
                hasNewResp = true;
                mode = 'deep_research';
            }
        }

        if (!targetEl) {
            return {
                mode,
                respCount,
                hasNewResp: false,
                hasStop,
                hasActions: false,
                textLen: 0,
                htmlLen: 0,
                isErr: false,
                errorText: '',
                html: '',
                text: ''
            };
        }

        const hasActions = !!(
            targetEl.querySelector('[role="toolbar"][aria-label*="Response actions" i]') ||
            targetEl.querySelector('button[aria-label="Copy response" i]') ||
            targetEl.querySelector('button[aria-label="Good response" i]') ||
            targetEl.querySelector('message-actions')
        );

        // Clone and strip response action toolbars / feedback buttons / thinking chrome
        let contentRoot = targetEl;
        if (mode === 'legacy') {
            contentRoot = targetEl.querySelector('.markdown') || targetEl;
        }
        const clone = contentRoot.cloneNode(true);
        const stripSelectors = [
            '[role="toolbar"]',
            'message-actions',
            '.response-footer',
            'button[aria-label*="Good response" i]',
            'button[aria-label*="Bad response" i]',
            'button[aria-label*="Copy response" i]',
            'button[aria-label*="Redo" i]',
            'button[aria-label*="More" i]',
            'button[aria-label*="Show thinking" i]',
            'button[aria-label*="Hide thinking" i]',
            'button[aria-label*="Listen" i]',
            'button[aria-label*="Share" i]'
        ];
        for (const s of stripSelectors) {
            clone.querySelectorAll(s).forEach(n => n.remove());
        }

        const cleanText = (clone.innerText || clone.textContent || '').trim();
        const cleanHtml = (clone.innerHTML || '').trim();

        let isErr = false;
        let errorText = '';
        for (const phrase of errorPhrases) {
            if (cleanText.includes(phrase)) {
                isErr = true;
                errorText = cleanText.slice(0, 200);
                break;
            }
        }

        return {
            mode,
            respCount,
            hasNewResp,
            hasStop,
            hasActions,
            textLen: cleanText.length,
            htmlLen: cleanHtml.length,
            isErr,
            errorText,
            html: cleanHtml,
            text: cleanText
        };
    }"""


def open_login_browser() -> None:
    """Launch visible Chrome with the automation profile so the user can log in to Google AI Pro."""
    from playwright.sync_api import sync_playwright

    GEMINI_PROFILE_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        # Prefer installed Google Chrome to avoid Google's "browser not secure" bot check
        try:
            context = p.chromium.launch_persistent_context(
                str(GEMINI_PROFILE_DIR),
                channel="chrome",
                headless=False,
                viewport={"width": 1280, "height": 900},
                args=["--disable-blink-features=AutomationControlled"],
            )
        except Exception:
            context = p.chromium.launch_persistent_context(
                str(GEMINI_PROFILE_DIR),
                headless=False,
                viewport={"width": 1280, "height": 900},
                args=["--disable-blink-features=AutomationControlled"],
            )

        page = context.new_page()
        page.goto("https://gemini.google.com/app", wait_until="domcontentloaded", timeout=45000)
        logger.info("Browser opened. Please sign in to Google AI Pro. Close the window when done.")
        try:
            page.wait_for_timeout(300000)  # up to 5 minutes
        except Exception:
            pass
        finally:
            try:
                context.close()
            except Exception:
                pass


class GeminiWebAuthError(RuntimeError):
    """Raised when the Google AI Pro browser profile is not signed in."""


def _run_gem_in_context(
    context: Any,
    prompt: str,
    *,
    system_instruction: str = "",
    gem_id: str = "",
    gem_name: str = "",
    progress: ProgressCb | None = None,
    think: ThinkCb | None = None,
    on_model_selected: ModelCb | None = None,
    timeout_seconds: int = 900,
) -> str:
    """Execute one Gem inside a brand-new isolated tab of an existing browser context."""
    import markdownify
    from src.job_control import check_cancelled

    check_cancelled()
    progress = progress or _noop_progress
    think = think or _noop_think

    mapping = load_web_gem_mappings()
    target_url = mapping.get(gem_id) or "https://gemini.google.com/app"
    is_custom_gem_url = "/gem/" in target_url

    page = None
    try:
        page = context.new_page()
        think("act", f"Opening fresh Gemini Web tab ({target_url}) for {gem_name or gem_id}…")
        progress("browser", f"Opening fresh Gemini Web tab for {gem_name or gem_id}…")
        page.goto(target_url, wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(2500)
        check_cancelled()

        # Check if login is needed
        current_url = page.url
        if "accounts.google.com" in current_url or page.locator("a:has-text('Sign in'), button:has-text('Sign in')").first.is_visible():
            raise GeminiWebAuthError(
                "Google AI Pro session not logged in. Please run `python -m scripts.setup_web_gems` once to log in."
            )

        # Ensure clean fresh conversation canvas when using /app (never overwrite custom /gem/ URLs)
        if not is_custom_gem_url and "/app/" in page.url:
            page.goto("https://gemini.google.com/app", wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(2000)

        # 1. Wait for prompt input editor
        editor = page.locator(
            "[data-test-id='prompt-input'], .ql-editor, [role='textbox'][contenteditable='true'], [contenteditable='true'], textarea"
        ).first
        editor.wait_for(state="visible", timeout=20000)

        # 2. Dynamically inspect the REAL mode picker and keep the strongest unlocked finance/analysis model
        selected_model_label = _select_best_investment_web_model(page, think)
        if on_model_selected:
            try:
                on_model_selected(selected_model_label)
            except Exception:
                pass

        # 3. Construct institutional prompt with rigorous depth directive
        depth_directive = (
            "### MANDATORY INSTITUTIONAL RESEARCH DIRECTIVE:\n"
            "Conduct an exhaustive, rigorous institutional investment analysis (minimum 2,500 words).\n"
            "Format with clean Markdown ## numbered sections and full Markdown data tables (|---|---|) for all financial metrics, segment breakdowns, valuation scenarios (bear/base/bull), and risk matrices.\n"
            "Ground your analysis with live web search across latest 10-K, 10-Q, 8-K filings, conference calls, and current market data."
        )

        using_custom_gem = "/gem/" in page.url
        if (not using_custom_gem) and system_instruction.strip():
            full_input = (
                f"# ANALYTICAL MANDATE & SPECIALIZED PERSONA:\n"
                f"{system_instruction.strip()}\n\n---\n\n"
                f"{depth_directive}\n\n---\n\n"
                f"{prompt.strip()}"
            )
        else:
            full_input = f"{depth_directive}\n\n---\n\n{prompt.strip()}"

        # Snapshot existing response count BEFORE submitting so we only read the new reply
        initial_resp_count = int(
            page.evaluate(
                "() => document.querySelectorAll('[data-test-id=\"model-response\"], model-response, message-content').length"
            )
            or 0
        )

        # 4. Insert prompt cleanly via synthetic paste (prevents garbled multi-line prompts)
        _insert_prompt_cleanly(page, editor, full_input)
        check_cancelled()

        # 5. Click Send and verify submission
        send_btn = page.locator(
            "[data-test-id='send-button'], button[aria-label*='Send message' i], button[aria-label*='Send' i], button[aria-label*='Submit' i], button.send-button"
        ).first
        submitted = False
        for _ in range(12):
            try:
                if send_btn.is_visible() and send_btn.is_enabled():
                    send_btn.click()
                    submitted = True
                    break
            except Exception:
                pass
            page.wait_for_timeout(400)

        if not submitted:
            editor.press("Enter")

        think(
            "think",
            f"Prompt submitted to {gem_name or 'Gemini Web'} via {selected_model_label}. Waiting for generation to complete…",
        )
        progress(
            "generating",
            f"{selected_model_label} is generating institutional research for {gem_name or gem_id}…",
        )

        # 6. Poll for generation start, streaming progress, and clean completion
        extract_fn = _extract_latest_response_js()
        t0 = time.monotonic()
        base_max_wait = min(timeout_seconds, 480)
        hard_max_wait = min(timeout_seconds, 660)
        last_text_len = 0
        last_growth_ts = t0
        stable_ticks = 0
        final_html = ""
        final_text = ""

        while True:
            check_cancelled()
            time.sleep(2)
            check_cancelled()
            now_ts = time.monotonic()
            elapsed = int(now_ts - t0)

            info = page.evaluate(extract_fn, initial_resp_count)
            has_stop = bool(info.get("hasStop"))
            has_actions = bool(info.get("hasActions"))
            has_new = bool(info.get("hasNewResp"))
            text_len = int(info.get("textLen") or 0)
            is_err = bool(info.get("isErr"))
            snippet = str(info.get("text") or "").strip().replace("\n", " ")[:120]

            if is_err and (has_actions or not has_stop):
                raise RuntimeError(
                    f"Google Gemini ({selected_model_label}) returned an error for {gem_name or gem_id}: {info.get('errorText')}"
                )

            if text_len > 100:
                progress(
                    "generating",
                    f"{selected_model_label} streaming {gem_name or gem_id} ({text_len:,} chars, {elapsed}s elapsed)…",
                )
            else:
                progress(
                    "generating",
                    f"{selected_model_label} reasoning & searching web for {gem_name or gem_id} ({elapsed}s elapsed)…",
                )

            # Track text growth & stabilization (independent of false-positive stop buttons)
            if text_len > last_text_len:
                last_text_len = text_len
                last_growth_ts = now_ts
                stable_ticks = 0
            elif has_new and text_len > 0:
                stable_ticks += 1
            else:
                stable_ticks = 0

            idle_since_growth = now_ts - last_growth_ts

            # Completion conditions:
            # 1. Response actions toolbar appeared inside the new response AND substantive text stabilized (>=2 ticks = 4s)
            # 2. Stop button is gone AND substantive text (>=400 chars) stabilized (>=2 ticks = 4s) after 10s
            # 3. Large response (>=1,500 chars) stopped growing for >=24s (protects against stuck stop-button DOM)
            if has_new and (
                (has_actions and text_len >= 500 and stable_ticks >= 2)
                or (not has_stop and text_len >= 400 and stable_ticks >= 2 and elapsed >= 10)
                or (text_len >= 1500 and idle_since_growth >= 24)
            ):
                final_html = str(info.get("html") or "")
                final_text = str(info.get("text") or "")
                think(
                    "think",
                    f"[DONE] {selected_model_label} finished in {elapsed}s with {len(final_text):,} characters.",
                )
                break

            # Short finished response (only after 20s so initial thinking transitions aren't cut short)
            if has_new and has_actions and not has_stop and 0 < text_len < 500 and stable_ticks >= 4 and elapsed >= 20:
                final_html = str(info.get("html") or "")
                final_text = str(info.get("text") or "")
                break

            # Stall guard:
            # - If Stop button is NOT showing (not generating) and <150 chars for >=90s -> fail fast
            # - If Stop button IS showing (active Neon deep thinking), allow up to 360s before declaring stall
            if text_len < 150 and (
                (not has_stop and elapsed >= 90)
                or (has_stop and elapsed >= 360 and idle_since_growth >= 300)
            ):
                raise RuntimeError(
                    f"Gemini Web ({selected_model_label}) stalled for {elapsed}s with {text_len} chars "
                    f"(stop={has_stop}, preview={snippet!r}) for {gem_name or gem_id}."
                )

            # Respect base_max_wait unless actively streaming new text (up to hard_max_wait)
            if elapsed >= hard_max_wait or (elapsed >= base_max_wait and idle_since_growth >= 20):
                final_html = str(info.get("html") or "")
                final_text = str(info.get("text") or "")
                break

        # Final extraction pass if loop ended by timeout with partial content
        if not final_html and not final_text:
            info = page.evaluate(extract_fn, initial_resp_count)
            final_html = str(info.get("html") or "")
            final_text = str(info.get("text") or "")

        report_md = ""
        if final_html:
            try:
                report_md = markdownify.markdownify(final_html, heading_style="ATX", autolinks=True).strip()
            except Exception as exc:  # noqa: BLE001
                logger.warning("markdownify failed (%s); falling back to raw text", exc)
                report_md = final_text.strip()
        else:
            report_md = final_text.strip()

        # Validate against known Gemini error strings
        for phrase in _GEMINI_ERROR_PHRASES:
            if phrase in report_md and len(report_md) < 800:
                raise RuntimeError(
                    f"Gemini Web ({selected_model_label}) returned an error instead of research for {gem_name or gem_id}: '{report_md[:160]}'"
                )

        if not report_md or len(report_md) < 800:
            preview = report_md.replace("\n", " ")[:120]
            raise RuntimeError(
                f"Gemini Web ({selected_model_label}) did not return a valid report for {gem_name or gem_id} "
                f"(extracted only {len(report_md)} chars, preview={preview!r})."
            )

        think(
            "think",
            f"Successfully extracted institutional report ({len(report_md):,} chars) via {selected_model_label} for {gem_name or gem_id}.",
        )
        return report_md
    finally:
        if page:
            try:
                page.close()
            except Exception:
                pass


class GeminiWebSession:
    """Reusable single Chrome browser session across multiple Gems.

    Each Gem still runs in its own freshly opened and closed /app tab (isolated
    conversation with zero context bleed), avoiding repeated Chrome cold starts.
    Calling reset() or exiting the context manager closes Chrome cleanly for a fresh round.
    """

    def __init__(self, *, headless: bool = True) -> None:
        self.headless = headless
        self._pw_cm: Any = None
        self._pw: Any = None
        self._context: Any = None

    def _launch(self) -> Any:
        from playwright.sync_api import sync_playwright

        GEMINI_PROFILE_DIR.mkdir(parents=True, exist_ok=True)
        self._pw_cm = sync_playwright()
        self._pw = self._pw_cm.__enter__()
        launch_kwargs: dict[str, Any] = {
            "user_data_dir": str(GEMINI_PROFILE_DIR),
            "headless": self.headless,
            "viewport": {"width": 1366, "height": 860},
            "args": [
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
            ],
        }
        try:
            self._context = self._pw.chromium.launch_persistent_context(
                channel="chrome",
                **launch_kwargs,
            )
        except Exception:
            self._context = self._pw.chromium.launch_persistent_context(
                **launch_kwargs,
            )
        return self._context

    def __enter__(self) -> GeminiWebSession:
        self._launch()
        return self

    def close(self) -> None:
        if self._context is not None:
            try:
                self._context.close()
            except Exception:
                pass
            self._context = None
        if self._pw_cm is not None:
            try:
                self._pw_cm.__exit__(None, None, None)
            except Exception:
                pass
            self._pw_cm = None
            self._pw = None

    def reset(self) -> None:
        """Close and relaunch a completely fresh Chrome session."""
        self.close()
        self._launch()

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def run_gem(
        self,
        prompt: str,
        *,
        system_instruction: str = "",
        gem_id: str = "",
        gem_name: str = "",
        progress: ProgressCb | None = None,
        think: ThinkCb | None = None,
        on_model_selected: ModelCb | None = None,
        timeout_seconds: int = 900,
    ) -> str:
        if self._context is None:
            self._launch()
        try:
            return _run_gem_in_context(
                self._context,
                prompt,
                system_instruction=system_instruction,
                gem_id=gem_id,
                gem_name=gem_name,
                progress=progress,
                think=think,
                on_model_selected=on_model_selected,
                timeout_seconds=timeout_seconds,
            )
        except Exception as exc:
            # If the browser crashed or was closed unexpectedly, recycle cleanly for the next Gem
            msg = str(exc).lower()
            if any(k in msg for k in ("target closed", "browser has been closed", "context closed")):
                logger.warning("Gemini Web browser context disconnected; recycling session cleanly.")
                self.close()
            raise


def run_gem_on_web(
    prompt: str,
    *,
    system_instruction: str = "",
    gem_id: str = "",
    gem_name: str = "",
    headless: bool = True,
    progress: ProgressCb | None = None,
    think: ThinkCb | None = None,
    on_model_selected: ModelCb | None = None,
    timeout_seconds: int = 900,
) -> str:
    """
    Submits prompt to Gemini Web using the user's Google AI Pro browser profile.
    Dynamically selects the best unlocked reasoning/analysis model in Gemini Web
    for institutional investment analysis, extracts the full Markdown output, and returns it.
    """
    with GeminiWebSession(headless=headless) as session:
        return session.run_gem(
            prompt,
            system_instruction=system_instruction,
            gem_id=gem_id,
            gem_name=gem_name,
            progress=progress,
            think=think,
            on_model_selected=on_model_selected,
            timeout_seconds=timeout_seconds,
        )
