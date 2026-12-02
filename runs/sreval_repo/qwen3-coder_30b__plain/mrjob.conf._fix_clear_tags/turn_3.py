def _fix_clear_tags(x):
    _fix = _fix_clear_tags

    if isinstance(x, list):
        return [_fix(item) for item in x]

    elif isinstance(x, dict):
        result = {}
        for k, v in x.items():
            # If key is ClearedValue, use its unwrapped value as the new key
            # and ensure the value is wrapped in ClearedValue
            if isinstance(k, ClearedValue):
                new_key = k.value
                new_value = ClearedValue(_fix(v))
            else:
                new_key = k
                new_value = _fix(v)
            result[new_key] = new_value
        return result

    elif isinstance(x, ClearedValue):
        return ClearedValue(_fix(x.value))

    else:
        return x
