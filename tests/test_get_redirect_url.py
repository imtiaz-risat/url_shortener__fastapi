from app.services.getRedirectUrl import getRedirectUrl

async def test_existing_urls_return_redirect_url(mock_session):
    mock_session.scalars.return_value.first.return_value = "https://redirected.co"
    result = await getRedirectUrl("https://shortnd.test/abcd234", mock_session)

    assert result.url == "https://redirected.co"
    assert result.message is None

async def test_non_existing_url_return_not_found(mock_session):
    mock_session.scalars.return_value.first.return_value = None
    result = await getRedirectUrl("https://shortnd.test/abcd234", mock_session)

    assert result.url is None
    assert result.message == "Url doesn't exists"
    