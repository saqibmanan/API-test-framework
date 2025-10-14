import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    base_url: str = os.getenv("BASE_URL", "https://reqres.in")
    timeout: int = int(os.getenv("TIMEOUT", "10"))
    ui_base_url: str | None = os.getenv("UI_BASE_URL")

    # Optional email params (for local sender script)
    email_host: str | None = os.getenv("EMAIL_HOST")
    email_port: int | None = int(os.getenv("EMAIL_PORT", "587")) if os.getenv("EMAIL_PORT") else None
    email_user: str | None = os.getenv("EMAIL_USER")
    email_pass: str | None = os.getenv("EMAIL_PASS")
    email_to: str | None = os.getenv("EMAIL_TO")

cfg = Config()
