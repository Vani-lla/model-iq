def make_safe_absolute_uri(base, rel=None):
    # bail if ACCEPTABLE_URI_SCHEMES is empty
    if not ACCEPTABLE_URI_SCHEMES:
        return ''

    # If base is None or empty string, return relative URL (or empty string if rel is None/empty)
    if not base:
        return rel if rel is not None else ''

    if rel is None:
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
