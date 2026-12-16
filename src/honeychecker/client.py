
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

HONEY_CHECKER_URL = os.getenv(
    "HONEY_CHECKER_URL",
    "http://127.0.0.1:8000"
).rstrip("/")
HONEY_CHECKER_URL = "http://127.0.0.1:8000"
API_KEY = os.getenv("HONEY_CHECKER_API_KEY")

if not API_KEY:
    raise RuntimeError("Honeychecker API key is not configured.")

HEADERS = {
    "X-API-Key": API_KEY
}


def register_index_remotely(user_id: int, genuine_index: int) -> str:
    """Register the genuine password index with the Honeychecker."""
    try:
        response = httpx.post(
            f"{HONEY_CHECKER_URL}/register-index",
            json={
                "user_id": user_id,
                "genuine_index": genuine_index
            },
            headers=HEADERS,
            timeout=5.0
        )
        response.raise_for_status()
        return response.json()["result"]

    except httpx.HTTPError as error:
        raise RuntimeError(
            "Unable to register index with Honeychecker."
        ) from error


def check_index_remotely(user_id: int, submitted_index: int) -> str:
    """Ask the Honeychecker API to verify a candidate index."""
    try:
        response = httpx.post(
            f"{HONEY_CHECKER_URL}/check-index",
            json={
                "user_id": user_id,
                "submitted_index": submitted_index
            },
            headers=HEADERS,
            timeout=5.0
        )
        response.raise_for_status()
        return response.json()["result"]

    except httpx.HTTPError as error:
        raise RuntimeError(
            "Unable to communicate with Honeychecker."
        ) from error
