import hashlib
from app.services.hashing import short_hash

def test_short_hash():
    url="https://www.google.com"
    expected = hashlib.sha256(url.encode()).hexdigest()[:7]

    assert short_hash(url) == expected
