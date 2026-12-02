def set_item(d, keys, value):
    if not isinstance(keys, list):
        d[keys] = value
        return
    
    if not keys:  # Empty list case
        return
    
    item = d
    for key in keys[:-1]:  # Navigate to the parent of the final key
        try:
            item_key, item_value = _get_item_key_and_value(item, key)
            item = item_value
        except (IndexError, KeyError):
            # Create missing intermediate structure
            new_value = _new_item_value(key)
            _set_item_value(item, key, new_value)
            item = new_value
    
    # Set the final value
    _set_item_value(item, keys[-1], value)
