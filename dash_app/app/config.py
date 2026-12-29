from pydantic import BaseModel
from pathlib import Path
import tomllib
import os
from backend.settings import Settings

CONFIG_PATH = os.getenv("CONFIG_PATH", Path(__file__).parent.parent.resolve() / "config/config.toml")

SETTINGS = Settings()


class Config(BaseModel):
    connection_string: str
    api_token: str
    api_url: str
    basic: bool


def load_config() -> Config:
    config_raw = tomllib.loads(
        Path(CONFIG_PATH).read_text()
    )
    config = Config(**config_raw)

    user = SETTINGS.POSTGRES_USER
    pw = SETTINGS.POSTGRES_PASSWORD
    db = SETTINGS.POSTGRES_DB

    config.connection_string = f"postgresql+psycopg2://{user}:{pw}@db:5432/{db}"
    return config
