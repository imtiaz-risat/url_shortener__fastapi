import os
import pytest
from unittest.mock import AsyncMock, MagicMock
from sqlalchemy.ext.asyncio import AsyncSession

os.environ["DATABASE_URL"] = "postgresql+asyncpg://test:test@localhost:5432/test_db"
os.environ["BASE_URL"] = "http://shortnd.test/"
os.environ["SHORTCODE_LENGTH"] = "7"

@pytest.fixture
def mock_session():
    session = AsyncMock(spec=AsyncSession)
    session.scalars.return_value = MagicMock()
    session.add = MagicMock()
    return session
