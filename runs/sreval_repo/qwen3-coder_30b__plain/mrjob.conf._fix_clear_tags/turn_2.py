def _fix_clear_tags(x):
    """Process nested structures and ensure ClearedValue wrappers are properly handled."""
    
    if isinstance(x, list):
        # Process each item in the list, but unwrap ClearedValue objects
        result = []
        for item in x:
            if isinstance(item, ClearedValue):
                # Unwrap ClearedValue objects in lists
                result.append(_fix_clear_tags(item.value))
            else:
                result.append(_fix_clear_tags(item))
        return result
    
    elif isinstance(x, dict):
        # Process dictionary items recursively
        return dict((_fix_clear_tags(k), _fix_clear_tags(v)) for k, v in x.items())
    
    elif isinstance(x, ClearedValue):
        # Unwrap ClearedValue to get the underlying value
        return _fix_clear_tags(x.value)
    
    else:
        # Return primitive values as-is
        return x
