from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # App
    app_name: str = "Printer Control Server"
    debug: bool = False

    # Auth
    admin_password: str
    viewer_password: str
    session_secret: str

    # Printers
    printer_ips: List[str]
    poll_interval_seconds: int = 2

    class Config:
        env_file = ".env"


settings = Settings()