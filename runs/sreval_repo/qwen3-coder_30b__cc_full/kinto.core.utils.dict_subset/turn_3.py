def dict_subset(d, keys):
    """Return a new dictionary containing only the specified keys and their values from d."""
    result = {}

    for key in keys:
        if '.' in key:
            # Handle nested keys
            parts = key.split('.')
            current = d
            try:
                # Navigate to the parent of the final part
                for part in parts[:-1]:
                    current = current[part]

                # Check if the final part exists
                if parts[-1] in current:
                    # If we're building a nested structure, we need to make sure 
                    # the parent path is properly constructed in result
                    if len(parts) == 1:
                        result[key] = current[parts[-1]]
                    else:
                        # Build the nested structure
                        temp_result = result
                        for part in parts[:-1]:
                            if part not in temp_result:
                                temp_result[part] = {}
                            temp_result = temp_result[part]
                        temp_result[parts[-1]] = current[parts[-1]]
            except (KeyError, TypeError):
                # If any part of the path doesn't exist, skip this key
                pass
        else:
            # Handle regular keys
            if key in d:
                result[key] = d[key]

    return result
