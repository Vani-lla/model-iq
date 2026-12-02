def _split_key_indexes(key):
    """
    Split a string containing indexes in square brackets into a list of its component parts.
    """
    if not isinstance(key, str):
        return [key]
    
    # Find all index patterns like [123], ['123'], ["123"]
    pattern = r"(\[[\'\"]*(\d+)[\'\"]*\])"
    matches = list(re.finditer(pattern, key))
    
    if not matches:
        return [key]
    
    # Split the string at index positions
    parts = []
    last_end = 0
    
    for match in matches:
        # Add the part before this index
        if match.start() > last_end:
            parts.append(key[last_end:match.start()])
        
        # Add the index itself (as integer)
        index_str = match.group(2)
        parts.append(int(index_str))
        
        last_end = match.end()
    
    # Add the remaining part after the last index
    if last_end < len(key):
        parts.append(key[last_end:])
    
    return parts
