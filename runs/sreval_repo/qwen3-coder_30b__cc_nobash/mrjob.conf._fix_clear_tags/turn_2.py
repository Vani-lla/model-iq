def _fix_clear_tags(x):
    """Recursively process a nested data structure (which may include lists,
    dictionaries, or ClearedValue wrappers) to resolve and simplify any
    ClearedValue wrappers within it."""
    if isinstance(x, ClearedValue):
        return _fix_clear_tags(x.value)
    elif isinstance(x, list):
        return [_fix_clear_tags(item) for item in x]
    elif isinstance(x, dict):
        return {key: _fix_clear_tags(value) for key, value in x.items()}
    else:
        return x
