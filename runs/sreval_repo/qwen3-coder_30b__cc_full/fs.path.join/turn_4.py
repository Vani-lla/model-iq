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

    # Handle absolute paths - if any path is absolute, we start from it
    # and ignore all previous components
    absolute_path = None
    for i, path in enumerate(paths):
        if path and path.startswith("/"):
            absolute_path = i
            break

    if absolute_path is not None:
        # If we have an absolute path, join everything from that point onwards
        # but strip leading slashes from components
        joined = "/".join(path.strip("/") for path in paths[absolute_path:] if path)
        result = "/" + joined
    else:
        # No absolute paths, just join normally
        joined = "/".join(path.strip("/") for path in paths if path)
        result = joined

    # Normalize the result to remove redundant separators and up-level references
    normalized = normpath(result)

    # Return as absolute path if any input was absolute, otherwise relative
    if absolute_path is not None:
        return normalized
    else:
        return normalized if normalized != "" else "."
