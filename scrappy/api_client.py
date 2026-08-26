import requests
from scrappy.config import get_server_url


def create_paste(
    content: str, custom_id: str | None = None, overwrite: bool = False
) -> str:
    base_url = get_server_url()
    payload = {"content": content, "slug": custom_id, "overwrite": overwrite}

    try:
        response = requests.post(f"{base_url}/snippets", json=payload, timeout=5)

        if response.status_code == 400:
            error_msg = response.json().get("detail", "Bad Request")
            raise Exception(error_msg)

        response.raise_for_status()
        data = response.json()
        return f"{base_url}/{data['slug']}"
    except requests.exceptions.ConnectionError:
        raise Exception(f"Could not connect to backend server at {base_url}")


def fetch_paste(slug: str) -> str:
    base_url = get_server_url()
    try:
        response = requests.get(f"{base_url}/snippets/{slug}", timeout=5)
        if response.status_code == 404:
            raise Exception(f"Snippet '{slug}' not found.")
        response.raise_for_status()
        return response.text
    except requests.exceptions.ConnectionError:
        raise Exception(f"Could not connect to backend server at {base_url}")


def remove_paste(slug: str) -> str:
    base_url = get_server_url()
    try:
        response = requests.delete(f"{base_url}/snippets/{slug}", timeout=5)
        if response.status_code == 404:
            raise Exception(f"Snippet '{slug}' not found.")
        response.raise_for_status()
        return f"Snippet '{slug}' deleted successfully."
    except requests.exceptions.ConnectionError:
        raise Exception(f"Could not connect to backend server at {base_url}")
