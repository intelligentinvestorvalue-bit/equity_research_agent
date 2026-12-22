"""Shared configuration for CLI, API, and engines."""

from pathlib import Path

from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = ROOT_DIR / "output"
FILINGS_DIR = ROOT_DIR / "data" / "filings"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    ollama_base_url: str = "http://127.0.0.1:11434"
    ollama_model: str = "llama3"
    # Google AI Studio / Gemini (optional). Accepts GOOGLE_AI_API_KEY or GEMINI_API_KEY.
    google_ai_api_key: str = Field(
        default="",
        validation_alias=AliasChoices("GOOGLE_AI_API_KEY", "GEMINI_API_KEY", "google_ai_api_key"),
    )
    google_ai_model: str = "auto"
    # Queue / auto jobs use this when no UI choice is provided (always ollama by product policy).
    default_llm_provider: str = "ollama"
    sec_user_agent: str = "EquityResearchAgent local-dev@example.com"
    host: str = "0.0.0.0"
    port: int = 8000
    # Optional shared PIN for LAN access (empty = open on local network)
    access_pin: str = ""

    # Email distribution settings for individual PDF reports
    report_recipient_email: str = Field(
        default="intelligentinvestorvalue@gmail.com",
        validation_alias=AliasChoices("REPORT_RECIPIENT_EMAIL", "report_recipient_email"),
    )
    smtp_host: str = Field(
        default="smtp.gmail.com",
        validation_alias=AliasChoices("SMTP_HOST", "smtp_host"),
    )
    smtp_port: int = Field(
        default=587,
        validation_alias=AliasChoices("SMTP_PORT", "smtp_port"),
    )
    smtp_user: str = Field(
        default="intelligentinvestorvalue@gmail.com",
        validation_alias=AliasChoices("SMTP_USER", "SMTP_EMAIL", "smtp_user"),
    )
    smtp_password: str = Field(
        default="",
        validation_alias=AliasChoices("SMTP_PASSWORD", "SMTP_APP_PASSWORD", "GMAIL_APP_PASSWORD", "smtp_password"),
    )
    email_pdf_reports_enabled: bool = Field(
        default=True,
        validation_alias=AliasChoices("EMAIL_PDF_REPORTS_ENABLED", "email_pdf_reports_enabled"),
    )


settings = Settings()
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FILINGS_DIR.mkdir(parents=True, exist_ok=True)
