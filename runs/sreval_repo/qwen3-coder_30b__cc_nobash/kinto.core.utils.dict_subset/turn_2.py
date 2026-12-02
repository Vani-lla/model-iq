def dict_subset(d, keys):
    """Return a new dictionary containing only the specified keys and their values from d."""
    result = {}
    for key in keys:
        if '.' in key:
            # Handle nested keys
            parts = key.split('.')
            current = d
            try:
                for part in parts:
                    current = current[part]
                result[key] = current
            except (KeyError, TypeError):
                # If any part of the path doesn't exist, skip this key
                continue
        else:
            # Handle regular keys
            if key in d:
                result[key] = d[key]
    return result
