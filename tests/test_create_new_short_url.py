from app.services.createNewShortUrl import createNewShortUrl
from app.services.hashing import short_hash
from unittest.mock import patch

# async def test_create_new_short_url(mock_session):
#     long_url = "https://longgg.com"
#     expected = "http://shortnd.test/" + short_hash(long_url)

#     result = await createNewShortUrl(long_url, mock_session)

#     assert result.short_url == expected
#     assert result.message == "Short url created"


async def test_create_new_short_url(mock_session):
    fake_hash_code = "abcd567"
    with patch("app.services.createNewShortUrl.short_hash", return_value=fake_hash_code) as mock_hash:
        long_url = "https://longgg.com"
        expected = "http://shortnd.test/" + mock_hash(long_url)

        result = await createNewShortUrl(long_url, mock_session)

        assert result.short_url == expected
        assert result.message == "Short url created"
