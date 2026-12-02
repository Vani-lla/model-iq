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

    # Split the key by brackets to get components
    result = []
    current_part = ""

    i = 0
    while i < len(key):
        char = key[i]
        if char == '[':
            # Add the part before the bracket
            if current_part:
                result.append(current_part)
                current_part = ""

            # Extract the content within brackets
            bracket_content = ""
            i += 1  # Move past the opening bracket
            while i < len(key) and key[i] != ']':
                bracket_content += key[i]
                i += 1

            # Skip the closing bracket
            if i < len(key) and key[i] == ']':
                i += 1

            # Parse the index
            bracket_content = bracket_content.strip()
            # Remove quotes if present
            if (bracket_content.startswith("'") and bracket_content.endswith("'")) or \
               (bracket_content.startswith('"') and bracket_content.endswith('"')):
                bracket_content = bracket_content[1:-1]

            try:
                result.append(int(bracket_content))
            except ValueError:
                result.append(bracket_content)
        else:
            current_part += char
            i += 1

    # Add the last part if it exists
    if current_part:
        result.append(current_part)

    return result
