import hashlib

code_length: int = 7

def short_hash(long_url: str):
    encoded_url = long_url.encode()
    short_code = hashlib.sha256(encoded_url).hexdigest()
    short_code = short_code[:code_length]

    return short_code
