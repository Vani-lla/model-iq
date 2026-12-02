def join(*paths):
    # type: (*Text) -> Text
    """Join multiple path strings into a single combined path.

    Arguments:
        *paths (str): Path components to join.

    Returns:
        str: A joined path.

    Example:
        >>> join('foo', 'bar', 'baz')
        'foo/bar/baz'
        >>> join('/foo', 'bar', 'baz')
        '/foo/bar/baz'

    """
    if not paths:
        return ""

    # Filter out empty paths
    paths = [path for path in paths if path]

    if not paths:
        return ""

    # If the first path is absolute, preserve it
    is_absolute = paths[0].startswith("/")

    # Join all paths with "/"
    joined = "/".join(paths)

    # Normalize the result to handle any ".." or "." components
    normalized = normpath(joined)

    # If the original was absolute, ensure the result is absolute
    if is_absolute and not normalized.startswith("/"):
        normalized = "/" + normalized

    return normalized
