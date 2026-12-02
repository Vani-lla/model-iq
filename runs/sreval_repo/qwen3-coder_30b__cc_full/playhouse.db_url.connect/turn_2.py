def connect(url, unquote_password=False, **connect_params):
    from urllib.parse import urlparse
    parsed = urlparse(url)
    return parsed
