def join(*paths):
    # type: (*Text) -> Text
    """Join multiple path strings into a single combined path.

    Arguments:
        *paths (str): Path components to join.

    Returns:
        str: A combined path.

    Example:
        >>> join('foo', 'bar', 'baz')
        'foo/bar/baz'
        >>> join('/foo', 'bar', 'baz')
        '/foo/bar/baz'

    """
    if not paths:
        return ""
    
    # Handle the case where the first path is absolute
    absolute = False
    if paths[0] and paths[0].startswith("/"):
        absolute = True
    
    # Join all paths and normalize
    joined = "/".join(paths)
    normalized = normpath(joined)
    
    # Ensure absolute paths start with "/"
    if absolute and not normalized.startswith("/"):
        normalized = "/" + normalized
    
    return normalized
