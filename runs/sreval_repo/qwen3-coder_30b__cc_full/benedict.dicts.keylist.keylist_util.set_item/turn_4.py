def set_item(d, keys, value):
    if not isinstance(keys, list):
        d[keys] = value
