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

    # If the first path is absolute, we'll start from there
    # Otherwise, we'll build a relative path
    if paths[0].startswith("/"):
        # Start with the first absolute path and join the rest to it
        result = paths[0]
        for path in paths[1:]:
            if path.startswith("/"):
                # If we encounter another absolute path, replace the current result
                result = path
            else:
                # Join relative path components
                result = combine(result, path)
    else:
        # All paths are relative - join them all together
        result = paths[0]
        for path in paths[1:]:
            result = combine(result, path)

    # Normalize the final result to remove redundant separators and up-level references
    normalized = normpath(result)

    return normalized
