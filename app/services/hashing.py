import hashlib
from app.config import settings

def short_hash(long_url: str):
    encoded_url = long_url.encode()
    short_code = hashlib.sha256(encoded_url).hexdigest()
    short_code = short_code[:settings.shortcode_length]

    return short_code
