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

    # Join all paths with forward slashes
    joined = "/".join(path.strip("/") for path in paths if path)

    # If any path was absolute, the result should be absolute
    if paths and paths[0] and paths[0].startswith("/"):
        return "/" + joined
    else:
        return joined
