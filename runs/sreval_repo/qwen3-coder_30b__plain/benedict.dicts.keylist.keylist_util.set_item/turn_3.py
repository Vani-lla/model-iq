def set_item(d, keys, value):
    if not keys:
        return
    
    if not isinstance(keys, list):
        d[keys] = value
        return
    
    item = d
    for i in range(len(keys) - 1):
        key = keys[i]
        try:
            item_key, item_value = _get_item_key_and_value(item, key)
            item = item_value
        except (IndexError, KeyError):
            # Create new dict or list based on the type of the next key
            next_key = keys[i+1]
            index = _get_index(next_key)
            if index is not None:
                new_item = []
            else:
                new_item = {}
            _set_item_value(item, key, new_item)
            item = new_item
    
    last_key = keys[-1]
    _set_item_value(item, last_key, value)
