from datetime import date

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

# Load .env into the environment, so Pydantic AI finds GROQ_API_KEY and the other provider keys.
load_dotenv()


class Settings(BaseSettings):
    google_client_id: str
    google_client_secret: str
    google_refresh_token: str
    database_url: str
    # Provider for model names that do not already include "provider:".
    # The matching key is GROQ_API_KEY, ANTHROPIC_API_KEY, OPENAI_API_KEY, and so on.
    llm_provider: str = "groq"
    classifier_model: str = "openai/gpt-oss-20b"
    agent_model: str = "openai/gpt-oss-120b"
    poll_interval_seconds: int = 60
    # Comma-separated senders. Empty means reply to every inbox message.
    reply_allow_from: str = ""
    # First day to answer, YYYY-MM-DD. Empty means no date limit.
    reply_after: str = ""
    dashboard_username: str = "admin"
    dashboard_password: str = ""

    def allowed_senders(self) -> list[str]:
        return [part.strip().lower() for part in self.reply_allow_from.split(",") if part.strip()]

    def reply_after_date(self) -> date | None:
        raw = self.reply_after.strip()
        if not raw:
            return None
        try:
            return date.fromisoformat(raw)
        except ValueError as error:
            raise ValueError("REPLY_AFTER must be YYYY-MM-DD, for example 2026-12-16.") from error


settings = Settings()
