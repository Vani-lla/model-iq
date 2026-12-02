def dict_subset(d, keys):
    """Return a new dictionary containing only the specified keys and their values from d.

    :param dict d: the source dictionary
    :param list keys: list of keys to include in the result
    :rtype: dict
    """
    result = {}
    
    for key in keys:
        if '.' in key:
            # Handle nested key path
            keys_path = key.split('.')
            current_dict = d
            try:
                for k in keys_path[:-1]:
                    current_dict = current_dict[k]
                # Add the final value to result
                result[keys_path[-1]] = current_dict[keys_path[-1]]
            except (KeyError, TypeError):
                # If any key in the path doesn't exist or if we hit a non-dict type,
                # skip this key
                continue
        else:
            # Handle regular key
            if key in d:
                result[key] = d[key]
    
    return result
