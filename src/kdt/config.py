from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    api_key: str | None = os.getenv("STACKEXCHANGE_KEY")
    site: str = os.getenv("STACKEXCHANGE_SITE", "stackoverflow")
    base_url: str = "https://api.stackexchange.com/2.3"
    pagesize: int = 100
    default_sleep: float = 0.2  # seconds between calls to be polite

settings = Settings()
