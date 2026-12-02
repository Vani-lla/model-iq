def _split_key_indexes(key):
    """
    Split a key containing indexes in square brackets into its component parts.
    eg. 'item[0]' -> ['item', 0].
    Only splits if the string contains square brackets and ends with a closing bracket.
    Otherwise, returns the string as a single-element list.
    """
    if not type_util.is_string(key):
        return [key]

    # Only process if string contains square brackets and ends with closing bracket
    if '[' not in key or not key.endswith(']'):
        return [key]

    if "[" in key:
        keys = []
        while True:
            matches = re.findall(KEY_INDEX_RE, key)
            if matches:
                key = re.sub(KEY_INDEX_RE, "", key)
                index = int(matches[0])
                keys.insert(0, index)
                # keys.insert(0, { keylist_util.INDEX_KEY:index })
                continue
            keys.insert(0, key)
            break
        return keys
    return [key]
