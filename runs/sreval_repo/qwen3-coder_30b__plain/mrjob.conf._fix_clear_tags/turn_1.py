def _fix_clear_tags(x):
    """Recursively process a nested data structure to resolve ClearedValue wrappers.
    
    If x is a ClearedValue, return its wrapped value.
    If x is a list, recursively process each element.
    If x is a dictionary, recursively process each value.
    Otherwise, return x unchanged.
    """
    if isinstance(x, ClearedValue):
        return _fix_clear_tags(x.value)
    elif isinstance(x, list):
        return [_fix_clear_tags(item) for item in x]
    elif isinstance(x, dict):
        return {key: _fix_clear_tags(value) for key, value in x.items()}
    else:
        return x
