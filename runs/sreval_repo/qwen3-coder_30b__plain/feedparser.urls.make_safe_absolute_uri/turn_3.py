def make_safe_absolute_uri(base, rel=None):
    if not base:
        return rel or ''
    
    if rel is None or rel == '':
        return base
    
    # Convert relative URI to absolute URI
    try:
        # First, try to handle the case where base might be a relative path
        # and rel is a relative path that should be resolved against base
        if not base.endswith('/'):
            # If base doesn't end with '/', we treat it as a directory path
            # and resolve rel against it
            base = base + '/'
        
        # Use urljoin to make the URI absolute
        result = _urljoin(base, rel)
        
        # Validate that the resulting URI has an acceptable scheme
        parsed = urllib.parse.urlparse(result)
        if parsed.scheme and parsed.scheme not in ACCEPTABLE_URI_SCHEMES:
            return ''
            
        return result
    except Exception:
        return ''
