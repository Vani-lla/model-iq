def get_path(root, path, default=_UNSET):
    """Retrieve a value from a nested object using a specified lookup path.

    >>> data = {'a': {'b': {'c': 42}}}
    >>> get_path(data, 'a.b.c')
    42
    >>> get_path(data, 'a.b.d', default='not found')
    'not found'
    >>> get_path(data, 'a.x', default=None)
    None

    The path can be a string with dot notation or a list of keys.

    >>> get_path(data, ['a', 'b', 'c'])
    42
    >>> get_path(data, ['a', 'b', 'd'], default='missing')
    'missing'

    Supports various nested structures including dicts, lists, and objects
    with attribute access.
    """
    if not isinstance(path, (list, tuple)):
        path = path.split('.')

    try:
        for key in path:
            if isinstance(root, dict):
                root = root[key]
            elif isinstance(root, (list, tuple)) and isinstance(key, int):
                root = root[key]
            else:
                root = getattr(root, key)
        return root
    except (KeyError, IndexError, AttributeError, TypeError) as exc:
        if default is not _UNSET:
            return default
        raise PathAccessError(exc, key, path)
