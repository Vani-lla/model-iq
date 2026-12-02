def make_safe_absolute_uri(base, rel=None):
    # bail if ACCEPTABLE_URI_SCHEMES is empty
    if not ACCEPTABLE_URI_SCHEMES:
        return ''
    
    # if no relative URL provided, return base URL
    if rel is None:
        return base
    
    # join the URLs
    uri = _urljoin(base, rel)
    
    # parse the URI to check scheme
    parsed = urllib.parse.urlparse(uri)
    
    # if scheme is not in acceptable list, return empty string
    if parsed.scheme and parsed.scheme not in ACCEPTABLE_URI_SCHEMES:
        return ''
    
    # convert to IDN if needed
    try:
        uri = convert_to_idn(uri)
    except Exception:
        # if conversion fails, return the original URI
        pass
    
    return uri
