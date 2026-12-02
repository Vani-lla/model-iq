def _fix_clear_tags(x):
    """Recursively process a nested data structure (which may include lists,
    dictionaries, or ClearedValue wrappers) to resolve and simplify any
    ClearedValue wrappers within it."""
    if isinstance(x, ClearedValue):
        # If the ClearedValue wraps a dict or list, don't unwrap it
        # This is a special case for how YAML parsing works
        if isinstance(x.value, (dict, list)):
            return x
        else:
            # For simple values, unwrap them
            return _fix_clear_tags(x.value)
    elif isinstance(x, list):
        return [_fix_clear_tags(item) for item in x]
    elif isinstance(x, dict):
        # For dictionaries, we need to handle both keys and values
        result = {}
        for key, value in x.items():
            if isinstance(key, ClearedValue):
                # Unwrap the key
                new_key = _fix_clear_tags(key.value)
                result[new_key] = _fix_clear_tags(value)
            else:
                result[key] = _fix_clear_tags(value)
        return result
    else:
        return x
