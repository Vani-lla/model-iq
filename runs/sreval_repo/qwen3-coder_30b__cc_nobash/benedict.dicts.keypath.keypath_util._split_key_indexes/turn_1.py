def _split_key_indexes(key):
    """
    Split a key containing indexes in square brackets into its component parts.
    eg. 'item[0]' -> ['item', 0].
    """
    if not type_util.is_string(key):
        return [key]

    # Split by square brackets to get components
    # This regex splits on opening brackets but keeps the brackets
    pattern = r'(\[.*?\])'
    parts = re.split(pattern, key)

    result = []
    for part in parts:
        if not part:
            continue
        # If part contains brackets, extract the index
        if part.startswith('[') and part.endswith(']'):
            # Remove brackets
            index_str = part[1:-1].strip()
            # Remove quotes if present
            if (index_str.startswith("'") and index_str.endswith("'")) or \
               (index_str.startswith('"') and index_str.endswith('"')):
                index_str = index_str[1:-1]
            # Convert to int if possible
            try:
                result.append(int(index_str))
            except ValueError:
                result.append(index_str)
        else:
            # Regular key part
            result.append(part)

    return result
