def get_path(root, path, default=_UNSET):
    """
    Retrieve a value from a nested object using a specified lookup path.

    Args:
        root: The object to traverse
        path: A sequence of keys/indices or a string path (with dots as separators)
        default: The default value to return if the path is not found

    Returns:
        The value at the specified path, or default if not found

    Raises:
        PathAccessError: If the path cannot be accessed and no default is provided
    """
    if isinstance(path, str):
        path = path.split('.')

    cur = root
    try:
        for seg in path:
            original_seg = seg
            try:
                cur = cur[seg]
            except (KeyError, IndexError) as exc:
                raise PathAccessError(exc, original_seg, path)
            except TypeError as exc:
                try:
                    seg = int(seg)
                    cur = cur[seg]
                except (ValueError, KeyError, IndexError, TypeError):
                    if not isinstance(cur, (Mapping, Sequence)):
                        exc = TypeError(
                            '%r object is not indexable' % type(cur).__name__)
                    raise PathAccessError(exc, original_seg, path)
    except PathAccessError:
        if default is _UNSET:
            raise
        return default
    return cur
