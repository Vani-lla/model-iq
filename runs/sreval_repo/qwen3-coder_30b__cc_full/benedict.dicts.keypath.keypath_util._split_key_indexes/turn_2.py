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

    # Pattern to match valid integer indexes in square brackets (including quoted ones)
    pattern = r"\[([\'\"]*[-+]?\d+[\'\"]*)\]"

    # Find all matches with their positions
    matches = list(re.finditer(pattern, key))

    if not matches:
        return [key]

    # Check if the entire string is just an index (e.g., '[0]' or '[1]')
    if re.fullmatch(r'^\[[\'\"]*[-+]?\d+[\'\"]*\]$', key):
        # Extract and convert the index
        index_str = matches[0].group(1)
        try:
            # Handle quoted strings
            if index_str.startswith("'") or index_str.startswith('"'):
                index_str = index_str[1:-1]
            return [int(index_str)]
        except ValueError:
            return [key]

    # Check if all matches are valid integers (no invalid patterns like [*], [0:2], etc.)
    for match in matches:
        index_str = match.group(1)
        try:
            # Handle quoted strings
            if index_str.startswith("'") or index_str.startswith('"'):
                index_str = index_str[1:-1]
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
            # Handle quoted strings
            if index_str.startswith("'") or index_str.startswith('"'):
                index_str = index_str[1:-1]
            result.append(int(index_str))
        except ValueError:
            return [key]

        last_end = match.end()

    # Add the remaining part after the last match
    if last_end < len(key):
        result.append(key[last_end:])

    return result
