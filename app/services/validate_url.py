from fastapi import HTTPException, status
import validators

async def validate(long_url: str):
    # append https:// if missing
    if '://' not in long_url:
            long_url = "https://" + long_url

    if not validators.url(long_url, validate_scheme=is_http_or_https):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=[
                {"error": "Invalid URL"}
            ]
        )

    return long_url

def is_http_or_https(scheme: str):
    return scheme in ("http", "https")
     