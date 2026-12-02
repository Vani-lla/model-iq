def set_item(d, keys, value):
    if not keys:
        return

    # Handle case where keys is a single key (string or number)
    if not isinstance(keys, (list, tuple)):
        keys = [keys]

    # Navigate through the path
    current = d
    for i, key in enumerate(keys):
        if i == len(keys) - 1:
            # This is the final key, set the value
            _set_item_value(current, key, value)
        else:
            # Create intermediate structure if needed
            try:
                _, item_value = _get_item_key_and_value(current, key)
                current = item_value
            except (IndexError, KeyError):
                # Need to create new structure
                new_value = _new_item_value(key)
                _set_item_value(current, key, new_value)
                current = new_value
