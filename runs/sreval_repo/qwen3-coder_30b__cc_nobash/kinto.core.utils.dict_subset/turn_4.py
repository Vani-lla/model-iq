def dict_subset(d, keys):
    """Return a new dictionary containing only the specified keys and their values from d."""
    result = {}
    for key in keys:
        if '.' in key:
            # Handle nested keys by traversing the path
            parts = key.split('.')
            current = d
            try:
                # Navigate through all parts of the path
                for part in parts[:-1]:  # All parts except the last one
                    current = current[part]
                # Add the final value to result with the full key
                result[key] = current[parts[-1]]
            except (KeyError, TypeError):
                # Skip if any part of the path doesn't exist
                continue
        else:
            # Handle regular keys
            if key in d:
                result[key] = d[key]
    return result
