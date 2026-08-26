import json
from pathlib import Path

CONFIG_FILE = Path.home() / ".scrappy_config.json"
DEFAULT_URL = "https://scrappy-server.duckdns.org"


def get_server_url() -> str:
    """Reads the API URL from local storage or falls back to default."""
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text())
            return data.get("server_url", DEFAULT_URL)
        except Exception:
            pass
    return DEFAULT_URL


def set_server_url(url: str) -> None:
    """Saves a custom API server URL."""
    clean_url = url.rstrip("/")
    CONFIG_FILE.write_text(json.dumps({"server_url": clean_url}, indent=2))
