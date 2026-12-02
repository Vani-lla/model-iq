def _split_key_indexes(key):
    """
    Split a key containing indexes in square brackets into component parts.

    eg. 'item[0]' -> ['item', 0]
        'item[0][1]' -> ['item', 0, 1]
        'item[-1]' -> ['item', -1]
        "item['0']['-1']" -> ['item', 0, -1]
    """
    if not isinstance(key, str):
        return [key]

    # Pattern to match valid integer indexes in square brackets
    # This matches: [number], ['number'], ["number"] but NOT [0:2], [*], etc.
    pattern = r"\[([+-]?\d+)\]"

    # Find all matches with their positions
    matches = list(re.finditer(pattern, key))

    if not matches:
        return [key]

    # Check if any match is invalid (contains non-integer characters)
    for match in matches:
        index_str = match.group(1)  # This is the content inside brackets without quotes
        # If it's a valid integer, we can proceed
        try:
            int(index_str)
        except ValueError:
            return [key]

    # Build result by processing the string from left to right
    result = []
    last_end = 0

    for match in matches:
        # Add the part before this match
        if match.start() > last_end:
            result.append(key[last_end:match.start()])

        # Extract and convert the index
        index_str = match.group(1)
        try:
            # Handle quoted strings (they would have been matched by our pattern anyway)
            if index_str.startswith("'") or index_str.startswith('"'):
                index_str = index_str[1:-1]
            result.append(int(index_str))
        except ValueError:
            # If conversion fails, return the original key
            return [key]

        last_end = match.end()

    # Add the remaining part after the last match
    if last_end < len(key):
        result.append(key[last_end:])

    return result
