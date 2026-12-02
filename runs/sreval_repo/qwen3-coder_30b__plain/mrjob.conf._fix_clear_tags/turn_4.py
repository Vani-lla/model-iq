def _fix_clear_tags(x):
    _fix = _fix_clear_tags

    if isinstance(x, list):
        return [_fix(item) for item in x]

    elif isinstance(x, dict):
        # Handle the case where both normal keys and ClearedValue keys exist
        d = {}
        
        # First, collect all key-value pairs
        key_value_pairs = []
        for k, v in x.items():
            key_value_pairs.append((k, _fix(v)))
        
        # Process to handle precedence
        # We'll use a two-pass approach:
        # 1. Identify which keys are ClearedValue-wrapped
        # 2. Apply precedence rules
        
        # Create mapping from unwrapped keys to their values
        key_to_value = {}
        cleared_keys = set()
        
        for k, v in key_value_pairs:
            if isinstance(k, ClearedValue):
                unwrapped_key = _strip_clear_tag(k)
                key_to_value[unwrapped_key] = ClearedValue(v)
                cleared_keys.add(unwrapped_key)
            else:
                # If this normal key already has a ClearedValue version, skip it
                if k not in cleared_keys:
                    key_to_value[k] = v
        
        return key_to_value

    elif isinstance(x, ClearedValue):
        return ClearedValue(_fix(x.value))

    else:
        return x
