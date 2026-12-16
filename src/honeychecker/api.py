
import os
import hmac

from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel, Field
from dotenv import load_dotenv

from src.honeychecker.database import (
    initialize_honeychecker_database
)
from src.honeychecker.honeychecker import (
    check_password_index,
    store_genuine_index
)

# Load environment variables from the project .env file.
load_dotenv()

API_KEY = os.getenv("HONEY_CHECKER_API_KEY")

if not API_KEY:
    raise RuntimeError("Honeychecker API key is not configured.")

app = FastAPI(
    title="Honeychecker Service",
    description="A separate service for verifying genuine password indexes.",
    version="1.0.0"
)

initialize_honeychecker_database()


class IndexCheckRequest(BaseModel):
    user_id: int = Field(gt=0)
    submitted_index: int = Field(ge=0)


class IndexRegistrationRequest(BaseModel):
    user_id: int = Field(gt=0)
    genuine_index: int = Field(ge=0)


def verify_api_key(
    api_key: str | None = Header(default=None, alias="X-API-Key")
):
    if api_key is None or not hmac.compare_digest(api_key, API_KEY):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )


@app.get("/health")
def health_check():
    return {"status": "Honeychecker service is running"}


@app.post("/register-index", dependencies=[Depends(verify_api_key)])
def register_index(request: IndexRegistrationRequest):
    try:
        store_genuine_index(
            request.user_id,
            request.genuine_index
        )
        return {"result": "REGISTERED"}
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to register genuine index"
        )


@app.post("/check-index", dependencies=[Depends(verify_api_key)])
def check_index(request: IndexCheckRequest):
    result = check_password_index(
        request.user_id,
        request.submitted_index
    )

    if result == "UNKNOWN_USER":
        raise HTTPException(
            status_code=404,
            detail="User not found in Honeychecker"
        )

    return {"result": result}
