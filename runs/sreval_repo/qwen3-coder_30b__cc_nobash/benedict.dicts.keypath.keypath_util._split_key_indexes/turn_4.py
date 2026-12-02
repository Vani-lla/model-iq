def _split_key_indexes(key):
    """
    Split a key containing indexes in square brackets into its component parts.
    eg. 'item[0]' -> ['item', 0].
    Only splits if the string contains square brackets and ends with a closing bracket.
    Otherwise, returns the string as a single-element list.
    Extracts each index as an integer and preserves the order of keys and indexes.
    """
    if not type_util.is_string(key):
        return [key]

    # Only process if string contains square brackets and ends with closing bracket
    if '[' not in key or not key.endswith(']'):
        return [key]

    # Use regex to find all index patterns and split accordingly
    result = []
    last_end = 0

    # Find all bracket expressions
    pattern = r'\[([^\]]*)\]'
    for match in re.finditer(pattern, key):
        start, end = match.span()

        # Add the part before this bracket expression
        if start > last_end:
            result.append(key[last_end:start])

        # Extract and parse the index
        index_content = match.group(1).strip()
        # Remove quotes if present
        if (index_content.startswith("'") and index_content.endswith("'")) or \
           (index_content.startswith('"') and index_content.endswith('"')):
            index_content = index_content[1:-1]

        try:
            result.append(int(index_content))
        except ValueError:
            result.append(index_content)

        last_end = end

    # Add the remaining part after the last bracket
    if last_end < len(key):
        result.append(key[last_end:])

    return result
