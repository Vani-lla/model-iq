def make_safe_absolute_uri(base, rel=None):
    # bail if ACCEPTABLE_URI_SCHEMES is empty
    if not ACCEPTABLE_URI_SCHEMES:
        # If ACCEPTABLE_URI_SCHEMES is empty, skip scheme checking and just join URLs
        if not base:
            return rel if rel else ''
        if not rel:
            return base
        return _urljoin(base, rel)

    # If base is None or empty, return rel (or empty string if rel is also None/empty)
    if not base:
        return rel if rel else ''

    # If rel is None or empty, return base
    if not rel:
        return base

    # Join the base and relative URI
    uri = _urljoin(base, rel)

    # Parse the resulting URI
    scheme, netloc, path, query, fragment = urllib.parse.urlsplit(uri)

    # If there's no scheme or an invalid scheme, return empty string
    if not scheme or scheme not in ACCEPTABLE_URI_SCHEMES:
        return ''

    # Reconstruct and return the URI
    return urllib.parse.urlunsplit((scheme, netloc, path, query, fragment))
