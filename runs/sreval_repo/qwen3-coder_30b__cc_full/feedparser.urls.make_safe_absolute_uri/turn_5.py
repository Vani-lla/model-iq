def make_safe_absolute_uri(base, rel=None):
    # bail if ACCEPTABLE_URI_SCHEMES is empty
    if not ACCEPTABLE_URI_SCHEMES:
        # If the set is empty, skip scheme checking and just join URLs
        if not base:
            return base if base is not None else ''
        if rel is None or rel == '':
            return base
        try:
            return urllib.parse.urljoin(base, rel)
        except (ValueError, TypeError):
            return ''

    # If base is None or empty string, return it (or empty string if rel is also None/empty)
    if not base:
        return base if base is not None else ''

    # If relative URL is None or empty, return the base URL as is
    if rel is None or rel == '':
        return base

    # Handle relative URI resolution
    try:
        # Use urllib.parse.urljoin to properly join the URLs
        result = urllib.parse.urljoin(base, rel)

        # Parse the result to check if it has an acceptable scheme
        parsed = urllib.parse.urlparse(result)
        if parsed.scheme and parsed.scheme not in ACCEPTABLE_URI_SCHEMES:
            # If the scheme is not acceptable, return empty string
            return ''

        return result
    except (ValueError, TypeError):
        # If there's any error in URL processing, return empty string
        return ''
