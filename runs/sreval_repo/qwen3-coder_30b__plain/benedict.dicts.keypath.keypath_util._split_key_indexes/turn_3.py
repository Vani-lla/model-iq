def _split_key_indexes(key):
    """
    Split a key into parts, extracting indexes as integers.
    
    Args:
        key (str): The key string to split
        
    Returns:
        list: List of key parts with indexes converted to integers
    """
    if not isinstance(key, str):
        return [key]
    
    # Find all index patterns like [1], ['2'], [3] etc.
    # This regex finds bracketed content that represents indexes
    pattern = r'\[([\'\"]*(\d+)[\'\"]*)\]'
    matches = list(re.finditer(pattern, key))
    
    if not matches:
        return [key]
    
    # Split the key at index positions and extract indexes as integers
    parts = []
    last_end = 0
    
    for match in matches:
        # Add the part before this index
        if match.start() > last_end:
            parts.append(key[last_end:match.start()])
        
        # Extract the index value and convert to int
        index_str = match.group(1)  # This gets the content inside brackets
        # Remove quotes if present and convert to int
        clean_index = index_str.strip("'\"")
        parts.append(int(clean_index))
        
        last_end = match.end()
    
    # Add the remaining part after the last index
    if last_end < len(key):
        parts.append(key[last_end:])
    
    return parts
