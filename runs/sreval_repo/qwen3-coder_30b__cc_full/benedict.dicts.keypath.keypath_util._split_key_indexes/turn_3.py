def _split_key_indexes(key):
    if "[" in key and key.endswith("]"):
        return [key]
    return [key]
