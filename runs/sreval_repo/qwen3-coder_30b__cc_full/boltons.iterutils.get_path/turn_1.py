def get_path(root, path, default=_UNSET):
    """
    Retrieve a value from a nested object using a specified lookup path.

    Args:
        root: The root object to traverse
        path: A sequence of keys/indices specifying the path to follow
        default: The default value to return if the path is not found

    Returns:
        The value at the specified path, or default if not found

    Raises:
        PathAccessError: If an error occurs during path traversal
    """
    current = root
    try:
        for segment in path:
            try:
                current = current[segment]
            except (KeyError, IndexError, TypeError) as exc:
                if default is not _UNSET:
                    return default
                raise PathAccessError(exc, segment, path)
        return current
    except Exception:
        if default is not _UNSET:
            return default
        raise
