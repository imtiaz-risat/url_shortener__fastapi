import pytest
from app.services.validate_url import validate, is_http_or_https
from fastapi import HTTPException

# async def test_validate():
#     assert await validate("google.com") == "https://google.com"

@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("singer.co", "https://singer.co"),
        ("http://gorilla.ko", "http://gorilla.ko"),
        ("https://dekhy.dm/?v=120d", "https://dekhy.dm/?v=120d")
    ]
)
async def test_valid_urls_validate(url, expected):
    assert await validate(url) == expected

@pytest.mark.parametrize("url",[
    "not a url", "deaa/asa", "https://wood", "ftp://wood.co", "google,com"
])
async def test_invalid_urls_raises_exception(url):
    with pytest.raises(HTTPException):
        await validate(url)

@pytest.mark.parametrize(
    ("schema", "allowed"),
    [
        ("https", True), ("http", True), ("www", False), ("ftp", False)
    ]
)
async def test_http_or_https(schema, allowed):
    assert is_http_or_https(schema) == allowed
