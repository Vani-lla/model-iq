def _split_key_indexes(key):
    import re
    KEY_INDEX_RE = r"\[(['\"]?)(-?\d+)\1\]$"
    if "[" in key and key.endswith("]"):
        keys = []
        current_key = key
        while True:
            match = re.search(KEY_INDEX_RE, current_key)
            if match:
                index = int(match.group(2))
                keys.insert(0, index)
                current_key = current_key[:match.start()]
                continue
            keys.insert(0, current_key)
            break
        return keys
    return [key]
