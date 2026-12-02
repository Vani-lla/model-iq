def set_item(d, keys, value):
    if not keys:
        return
    
    if not isinstance(keys, list):
        d[keys] = value
        return
    
    item = d
    for i in range(len(keys) - 1):
        key = keys[i]
        if key not in item:
            # Create a new dictionary at this key
            item[key] = {}
        item = item[key]
    
    last_key = keys[-1]
    item[last_key] = value
