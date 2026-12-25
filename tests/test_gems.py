"""Tests for multi-Gem equity research desk, prompt synthesis, and export pipeline."""

from __future__ import annotations

import zipfile
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.api import app
from src.gem_runner import _build_gem_user_prompt, run_gem_research
from src.gems import list_gems, get_gem
from src.jobs import job_store


def test_list_gems_contains_specialists_and_master() -> None:
    all_gems = list_gems(include_master=True)
    specialists = list_gems(include_master=False)
    assert len(specialists) >= 11
    assert len(all_gems) >= 12

    expected_ids = {
        "fundamental_deep_dive",
        "growth_tech_investor",
        "quality_compounder",
        "forensic_accounting_bear",
        "management_catalyst",
        "options_flows_execution",
        "competitive_peer_benchmarking",
        "macro_geopolitical_cycle",
        "dividend_capital_return",
        "technical_quant_momentum",
        "regulatory_legal_antitrust",
    }
    found_ids = {g.id for g in specialists}
    assert expected_ids.issubset(found_ids)

    for g in all_gems:
        assert g.name
        assert len(g.system_instruction) > 200


def test_get_gem_by_id() -> None:
    gem = get_gem("forensic_accounting_bear")
    assert gem is not None
    assert "Forensic" in gem.name
    assert "Altman Z-Score" in gem.system_instruction


def test_build_gem_user_prompt() -> None:
    ctx = {
        "ticker": "AAPL",
        "company_name": "Apple Inc.",
        "fundamentals": {
            "price": 220.0,
            "revenue": 380000000000,
            "free_cash_flow": 100000000000,
            "operating_margin": 0.30,
            "capital_structure": {"funded_debt": 105000000000, "cash": 60000000000},
        },
        "sec_business": "Designs iPhones, Macs, iPads, Services.",
        "sec_risks": "Global supply chain, China manufacturing, regulation.",
        "valuation_summary": "- Spot: $220.00\n- DCF Base: $240.00\n",
    }
    prompt = _build_gem_user_prompt(ctx, goal="Check iPhone 16 cycle")
    assert "AAPL" in prompt
    assert "Apple Inc." in prompt
    assert "iPhone 16" in prompt
    assert "$380,000,000,000" in prompt
    assert "Global supply chain" in prompt


def test_run_gem_research_generates_artifacts(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr("src.gem_runner.OUTPUT_DIR", tmp_path)

    fake_response = """# Fundamental Research Report: AAPL

## 1. Executive Summary & Target Price
- **Rating**: BUY
- **Target Price**: $250.00 (13.6% upside)

| Metric | Value |
| --- | --- |
| Spot Price | $220.00 |
| DCF Base | $245.00 |

## 2. Business Analysis
iPhone ecosystem and Services growth remain strong.
"""

    with patch("src.gem_runner.generate", return_value=fake_response), \
         patch("src.gem_runner._collect_context_for_gems", return_value={
             "ticker": "AAPL",
             "company_name": "Apple Inc.",
             "fundamentals": {"price": 220.0, "revenue": 3.8e11},
             "sec_business": "Electronics and Services.",
             "sec_risks": "Competition.",
             "valuation_summary": "DCF $245",
         }):

        result = run_gem_research(
            ticker="AAPL",
            company_name="Apple Inc.",
            selected_gem_ids=["fundamental_deep_dive", "forensic_accounting_bear"],
            goal="Test run",
            job_id="test_gem_job_1",
            llm_provider="ollama",
        )

        assert result["kind"] == "gems"
        assert result["ticker"] == "AAPL"
        assert len(result["gem_reports"]) == 2

        # Check files were created in output dir
        gem_dir = tmp_path / "gems" / "test_gem_job_1"
        assert (gem_dir / "AAPL_fundamental_deep_dive.md").is_file()
        assert (gem_dir / "AAPL_fundamental_deep_dive.pdf").is_file()
        assert (gem_dir / "AAPL_fundamental_deep_dive.docx").is_file()
        assert (gem_dir / "AAPL_forensic_accounting_bear.pdf").is_file()

        # Check zip archive
        zip_path = gem_dir / "AAPL_all_gem_reports.zip"
        assert zip_path.is_file()
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = zf.namelist()
            assert "AAPL_fundamental_deep_dive.pdf" in names
            assert "AAPL_fundamental_deep_dive.docx" in names
            assert "AAPL_forensic_accounting_bear.pdf" in names


def test_api_gem_endpoints() -> None:
    client = TestClient(app)

    # 1. Test GET /gems
    resp = client.get("/gems")
    assert resp.status_code == 200
    assert "Gemini Gem Research" in resp.text
    assert "Fundamental Deep Dive" in resp.text

    # 2. Test GET /api/gems/instructions
    resp_prompts = client.get("/api/gems/instructions")
    assert resp_prompts.status_code == 200
    prompts_data = resp_prompts.json()
    assert len(prompts_data) >= 7
    assert any(g["id"] == "fundamental_deep_dive" for g in prompts_data)


def test_is_deep_research_model() -> None:
    from src.llm_providers import is_deep_research_model

    assert is_deep_research_model("deep-research-pro-preview-12-2025") is True
    assert is_deep_research_model("deep-research-preview-04-2026") is True
    assert is_deep_research_model("deep_research_max") is True
    assert is_deep_research_model("gemini-3.6-flash") is False
    assert is_deep_research_model("llama3") is False
    assert is_deep_research_model(None) is False


def test_deep_research_interactions_polling(monkeypatch) -> None:
    from src.llm_providers import _generate_google_interactions

    monkeypatch.setattr("src.llm_providers.google_api_key", lambda: "fake-key")

    call_count = 0

    class MockResponse:
        def __init__(self, status_code: int, json_data: dict):
            self.status_code = status_code
            self._json_data = json_data
            self.text = "mock"

        def json(self):
            return self._json_data

    class MockClient:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def post(self, url, **kwargs):
            return MockResponse(200, {"id": "mock_interaction_123", "status": "in_progress"})

        def get(self, url, **kwargs):
            nonlocal call_count
            call_count += 1
            if call_count < 2:
                return MockResponse(200, {"status": "in_progress"})
            return MockResponse(200, {
                "status": "completed",
                "steps": [
                    {"type": "user_input", "content": [{"text": "prompt"}]},
                    {"type": "model_output", "content": [{"text": "# Pro Deep Research Report\n\nDeep analysis."}]},
                ],
            })

    monkeypatch.setattr("httpx.Client", MockClient)
    monkeypatch.setattr("time.sleep", lambda s: None)

    res = _generate_google_interactions(
        prompt="Analyze NVDA",
        system_instruction="You are a tech analyst.",
        model="deep-research-pro-preview-12-2025",
        poll_interval_seconds=0.01,
    )

    assert "# Pro Deep Research Report" in res
    assert "Deep analysis." in res
    assert call_count == 2


def test_post_gems_run_endpoint(monkeypatch) -> None:
    client = TestClient(app)

    # Mock run_gem_research so worker completes instantly
    monkeypatch.setattr(
        "src.gem_runner.run_gem_research",
        lambda **kwargs: {
            "kind": "gems",
            "ticker": "AAPL",
            "company_name": "Apple Inc.",
            "job_id": kwargs.get("job_id"),
            "model": kwargs.get("model"),
            "gem_reports": [],
            "report_count": 0,
        },
    )

    resp = client.post(
        "/gems/run",
        data={
            "ticker": "AAPL",
            "company_name": "Apple Inc.",
            "goal": "Test goal",
            "gem_ids": ["fundamental_deep_dive"],
            "model": "deep-research-pro-preview-12-2025",
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    redirect_url = resp.headers["location"]
    assert redirect_url.startswith("/gems/")
    job_id = redirect_url.split("/gems/")[1]
    from app.api import _delete_job_and_files

    _delete_job_and_files(job_id)


def test_gemini_web_pro_model_in_supported_models() -> None:
    from src.gems import DEFAULT_GEM_MODEL, SUPPORTED_GEM_MODELS

    assert DEFAULT_GEM_MODEL == "gemini-web-pro"
    model_ids = [m["id"] for m in SUPPORTED_GEM_MODELS]
    assert "gemini-web-pro" in model_ids
    assert model_ids[0] == "gemini-web-pro"
    web_model = next(m for m in SUPPORTED_GEM_MODELS if m["id"] == "gemini-web-pro")
    assert web_model["provider"] == "gemini_web"


def test_gems_page_defaults_to_ai_pro_web() -> None:
    client = TestClient(app)
    resp = client.get("/gems")
    assert resp.status_code == 200
    assert '<option value="gemini-web-pro" selected>' in resp.text


def test_post_gems_run_defaults_to_ai_pro_web(monkeypatch) -> None:
    client = TestClient(app)
    captured: dict[str, object] = {}

    def _fake_run(**kwargs):
        captured.update(kwargs)
        return {
            "kind": "gems",
            "ticker": "AAPL",
            "company_name": "Apple Inc.",
            "job_id": kwargs.get("job_id"),
            "model": kwargs.get("model"),
            "gem_reports": [],
            "report_count": 0,
        }

    monkeypatch.setattr("src.gem_runner.run_gem_research", _fake_run)

    resp = client.post(
        "/gems/run",
        data={
            "ticker": "AAPL",
            "gem_ids": ["fundamental_deep_dive"],
        },
        follow_redirects=False,
    )
    assert resp.status_code == 303
    job_id = resp.headers["location"].split("/gems/")[1]
    try:
        job = job_store.get(job_id)
        assert job is not None
        assert job.llm_provider == "gemini_web"
    finally:
        from app.api import _delete_job_and_files

        _delete_job_and_files(job_id)


def test_score_web_model_option_picks_best_unlocked_for_investment_analysis() -> None:
    from src.gemini_web_engine import score_web_model_option

    live_options = [
        {
            "role": "menuitemradio",
            "testid": "bard-mode-option-auto",
            "disabled": False,
            "text": "check_small | Auto | Adapts | to | your | needs",
        },
        {
            "role": "menuitemradio",
            "testid": "bard-mode-option-helium",
            "disabled": False,
            "text": "Everyday | help | New | Helium",
        },
        {
            "role": "menuitemradio",
            "testid": "bard-mode-option-neon",
            "disabled": False,
            "text": "Deeper | analysis | Neon",
        },
        {
            "role": "menuitem",
            "testid": "bard-mode-option-upsell_MODE_CATEGORY_ULTRA",
            "disabled": False,
            "text": "lock | Code | & | complex | work | Carbon",
        },
        {
            "role": "button",
            "testid": "",
            "disabled": False,
            "text": "prompt_suggestion | Draft copy for my product pages",
        },
    ]

    scores = {o["testid"] or "suggestion": score_web_model_option(o) for o in live_options}
    assert scores["bard-mode-option-upsell_MODE_CATEGORY_ULTRA"] < 0
    assert scores["suggestion"] < 0
    assert scores["bard-mode-option-neon"] > scores["bard-mode-option-auto"]
    assert scores["bard-mode-option-auto"] > scores["bard-mode-option-helium"]

    # Future higher-version Pro model should rank above older Pro
    future_pro = {"text": "Gemini 4.5 Pro | Advanced reasoning", "testid": "future", "disabled": False}
    older_pro = {"text": "Gemini 3.1 Pro | Advanced reasoning", "testid": "older", "disabled": False}
    assert score_web_model_option(future_pro) > score_web_model_option(older_pro)


def test_google_model_ranking_for_investment_analysis(monkeypatch) -> None:
    from src.llm_providers import rank_google_models_for_investment, score_google_model_for_investment

    fake_catalog = [
        {"name": "models/gemini-2.5-pro-preview-tts", "supportedGenerationMethods": ["generateContent"]},
        {"name": "models/gemini-3-pro-image", "supportedGenerationMethods": ["generateContent"]},
        {"name": "models/gemini-embedding-2", "supportedGenerationMethods": ["embedContent"]},
        {"name": "models/gemini-4-live", "supportedGenerationMethods": ["bidiGenerateContent"]},
        {
            "name": "models/gemini-3.5-flash-lite",
            "supportedGenerationMethods": ["generateContent"],
            "inputTokenLimit": 1048576,
            "outputTokenLimit": 65536,
            "thinking": True,
        },
        {
            "name": "models/gemini-3.8-flash",
            "supportedGenerationMethods": ["generateContent"],
            "inputTokenLimit": 1048576,
            "outputTokenLimit": 65536,
            "thinking": True,
        },
        {
            "name": "models/gemini-4-neon",
            "supportedGenerationMethods": ["generateContent"],
            "inputTokenLimit": 1048576,
            "outputTokenLimit": 65536,
            "thinking": True,
        },
        {
            "name": "models/deep-research-max-preview-04-2026",
            "supportedGenerationMethods": ["generateContent"],
            "inputTokenLimit": 1048576,
            "outputTokenLimit": 65536,
            "thinking": True,
        },
    ]

    assert score_google_model_for_investment(fake_catalog[0]) < 0
    assert score_google_model_for_investment(fake_catalog[1]) < 0
    assert score_google_model_for_investment(fake_catalog[2]) < 0
    assert score_google_model_for_investment(fake_catalog[3]) < 0

    monkeypatch.setattr("src.llm_providers.discover_google_models", lambda **kwargs: fake_catalog)

    inv_ranked = rank_google_models_for_investment(task="investment_analysis")
    assert inv_ranked[0] == "gemini-4-neon"
    assert inv_ranked.index("gemini-3.8-flash") < inv_ranked.index("gemini-3.5-flash-lite")

    dr_ranked = rank_google_models_for_investment(task="deep_research")
    assert dr_ranked[0] == "deep-research-max-preview-04-2026"


def test_generate_google_auto_fallback_on_quota_or_retired_model(monkeypatch) -> None:
    from src.llm_providers import _extract_interactions_output, _generate_google

    # Verify newer Interactions API "outputs" schema extraction
    assert _extract_interactions_output({"outputs": [{"type": "text", "text": "Memo body"}]}) == "Memo body"

    monkeypatch.setattr("src.llm_providers.google_api_key", lambda: "fake-key")
    monkeypatch.setattr(
        "src.llm_providers.rank_google_models_for_investment",
        lambda **kwargs: ["gemini-4-neon", "gemini-3.8-flash"],
    )

    attempted: list[str] = []

    def _fake_content(prompt, *, key, model_name, system_instruction=None):
        attempted.append(model_name)
        if model_name == "gemini-4-neon":
            raise RuntimeError("Google AI HTTP 429 (gemini-4-neon): RESOURCE_EXHAUSTED")
        return "Investment thesis via fallback model"

    monkeypatch.setattr("src.llm_providers._generate_google_content", _fake_content)

    out = _generate_google("Analyze AAPL", model="auto")
    assert out == "Investment thesis via fallback model"
    assert attempted == ["gemini-4-neon", "gemini-3.8-flash"]


def test_fresh_round_single_session_and_incremental_email(tmp_path, monkeypatch) -> None:
    """Verify single browser session per round, incremental email of solved Gems, and fresh retries until all solved."""
    monkeypatch.setattr("src.gem_runner.OUTPUT_DIR", tmp_path)
    monkeypatch.setattr("src.gem_runner._cancellable_sleep", lambda s: None)

    long_report = ("# Institutional Analysis\n\n## Valuation & Financials\n" + ("Detailed financial model and metrics. " * 30))

    session_launches = 0
    session_closes = 0
    gem_calls: list[tuple[int, str]] = []
    emailed_batches: list[list[str]] = []

    class FakeWebSession:
        def __init__(self, headless: bool = True):
            self.session_num = 0

        def __enter__(self):
            nonlocal session_launches
            session_launches += 1
            self.session_num = session_launches
            return self

        def close(self):
            nonlocal session_closes
            session_closes += 1

        def __exit__(self, *args):
            self.close()

        def run_gem(self, prompt, *, system_instruction="", gem_id="", gem_name="", progress=None, think=None, on_model_selected=None, timeout_seconds=900):
            gem_calls.append((self.session_num, gem_id))
            if on_model_selected:
                on_model_selected("Deeper analysis · Neon")
            # Round 1: first gem succeeds, second gem fails transiently
            if self.session_num == 1 and gem_id == "forensic_accounting_bear":
                raise RuntimeError("Transient Gemini error")
            return long_report

    def fake_send_email(*, ticker, company_name="", job_id="", gem_reports=None, pdf_files=None, recipient=None, model_name="", batch_note=""):
        names = [f[0] for f in (pdf_files or [])]
        emailed_batches.append(names)
        return {
            "sent": True,
            "recipient": "intelligentinvestorvalue@gmail.com",
            "pdf_count": len(names),
            "attached_files": names,
        }

    with patch("src.gemini_web_engine.GeminiWebSession", FakeWebSession), \
         patch("src.email_service.send_gem_pdf_reports", side_effect=fake_send_email), \
         patch("src.gem_runner.markdown_to_pdf_bytes", return_value=b"%PDF-1.4 mock"), \
         patch("src.gem_runner.markdown_to_docx_bytes", return_value=b"PK\x03\x04mock"), \
         patch("src.gem_runner._collect_context_for_gems", return_value={
             "ticker": "GOOG",
             "company_name": "Alphabet Inc.",
             "fundamentals": {"price": 195.0, "revenue": 3.5e11},
             "sec_business": "Search, Cloud, YouTube.",
             "sec_risks": "Antitrust.",
             "valuation_summary": "DCF $220",
         }):

        result = run_gem_research(
            ticker="GOOG",
            company_name="Alphabet Inc.",
            selected_gem_ids=["fundamental_deep_dive", "forensic_accounting_bear"],
            goal="Test fresh rounds",
            job_id="test_fresh_round_job",
            llm_provider="gemini_web",
            model="gemini-web-pro",
            max_rounds=5,
        )

    # 1. Exactly 2 fresh browser sessions launched (1 per round), NOT 3 (one per gem attempt)
    assert session_launches == 2
    assert session_closes == 2
    # Round 1 ran both gems in session 1; Round 2 ran ONLY the failed gem in fresh session 2
    assert gem_calls == [(1, "fundamental_deep_dive"), (1, "forensic_accounting_bear"), (2, "forensic_accounting_bear")]

    # 2. Email batch 1 sent ONLY the solved gem from Round 1; batch 2 sent ONLY the newly solved gem from Round 2
    assert emailed_batches == [
        ["GOOG_fundamental_deep_dive.pdf"],
        ["GOOG_forensic_accounting_bear.pdf"],
    ]

    # 3. Final result has all 2/2 solved with best model preserved
    assert result["completed_count"] == 2
    assert result["rounds_executed"] == 2
    assert result["email_status"]["batches_sent"] == 2
    assert result["email_status"]["pdf_count"] == 2
    assert "Deeper analysis · Neon" in result["model"]





