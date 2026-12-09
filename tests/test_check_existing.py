from app.models.shorturl import ShortURL
from app.services.checkExisting import checkExisting

async def test_returns_url_when_found(mock_session):
    mock_session.scalars.return_value.first.return_value = ShortURL(
        long_url="https://dogo.co", short_url="https://shortnd.xyz/abcd567"
    )
    result = await checkExisting("https://dogo.co", mock_session)

    assert result.short_url=="https://shortnd.xyz/abcd567"
    assert result.message=="Existing url found"

async def test_returns_none_when_not_found(mock_session):
    mock_session.scalars.return_value.first.return_value = None
    result = await checkExisting("https://dogo.co", mock_session)

    assert result is None
