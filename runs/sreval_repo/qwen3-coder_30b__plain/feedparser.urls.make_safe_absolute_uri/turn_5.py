def make_safe_absolute_uri(base, rel=None):
    if not base:
        return rel or ''
    if not rel:
        try:
            scheme = urllib.parse.urlparse(base)[0]
        except ValueError:
            return ''
        if not scheme or scheme in ACCEPTABLE_URI_SCHEMES:
            return base
        return ''
    uri = _urljoin(base, rel)
    
    # Check if ACCEPTABLE_URI_SCHEMES is empty or not defined
    try:
        if not ACCEPTABLE_URI_SCHEMES:
            # Skip scheme checking if the set is empty
            return uri
    except NameError:
        # ACCEPTABLE_URI_SCHEMES is not defined, skip scheme checking
        return uri
    
    # If we get here, we need to check the scheme
    if uri.strip().split(':', 1)[0] not in ACCEPTABLE_URI_SCHEMES:
        return ''
    return uri
