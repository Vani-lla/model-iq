def set_item(d, keys, value):
    if not keys:
        return

    # Navigate through the path to find where we need to set the value
    current = d
    for key in keys[:-1]:
        try:
            # Try to get the existing item
            _, current = _get_item_key_and_value(current, key)
        except (IndexError, KeyError):
            # If it doesn't exist, create it
            new_item = _new_item_value(key)
            _set_item_value(current, key, new_item)
            current = new_item

    # Set the final value
    _set_item_value(current, keys[-1], value)
