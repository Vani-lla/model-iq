def _fix_clear_tags(x):
    """Recursively process a nested data structure (which may include lists,
    dictionaries, or ClearedValue wrappers) to resolve and simplify any
    ClearedValue wrappers within it."""
    if isinstance(x, ClearedValue):
        return _fix_clear_tags(x.value)
    elif isinstance(x, list):
        return [_fix_clear_tags(item) for item in x]
    elif isinstance(x, dict):
        # Handle the case where keys might be ClearedValue-wrapped
        result = {}
        for key, value in x.items():
            # If key is a ClearedValue, use its unwrapped form as the key
            if isinstance(key, ClearedValue):
                unwrapped_key = _fix_clear_tags(key.value)
                result[unwrapped_key] = _fix_clear_tags(value)
            else:
                result[key] = _fix_clear_tags(value)
        return result
    else:
        return x
