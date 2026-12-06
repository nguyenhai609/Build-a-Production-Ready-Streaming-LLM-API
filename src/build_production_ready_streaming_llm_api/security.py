from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from src.build_production_ready_streaming_llm_api.config import settings

# Read the api key from
#
# X-API-KEY: course-secret
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)

def verify_api_key(api_key: str | None = Depends(api_key_header)):
    """
    Very simple API-Key authentication.
    """
    if api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
    
    return api_key