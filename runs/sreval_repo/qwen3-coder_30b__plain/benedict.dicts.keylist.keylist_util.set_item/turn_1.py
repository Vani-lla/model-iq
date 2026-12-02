def set_item(d, keys, value):
    if not keys:
        raise ValueError("Keys list cannot be empty")
    
    items = get_items(d, keys)
    if len(items) < len(keys):
        # Need to create the path
        item = d
        for i, key in enumerate(keys[:-1]):
            try:
                item_key, item_value = _get_item_key_and_value(item, key)
                item = item_value
            except (IndexError, KeyError):
                # Create missing items along the path
                new_item = _new_item_value(key)
                _set_item_value(item, key, new_item)
                item = new_item
    else:
        # Path already exists, just set the final value
        if len(items) > 0:
            last_item, last_key, _ = items[-1]
            if last_item is not None:
                _set_item_value(last_item, last_key, value)
            else:
                # This shouldn't happen in normal cases
                raise KeyError(f"Cannot set value at key: {keys[-1]!r}")
        else:
            # Set value at root level
            _set_item_value(d, keys[0], value)
