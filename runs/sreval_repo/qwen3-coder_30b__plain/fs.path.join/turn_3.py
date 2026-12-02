def join(*paths):
    if not paths:
        return ""
    
    # Find the last absolute path (if any) and start from there
    last_abs_index = -1
    for i, p in enumerate(paths):
        if p and p.startswith('/'):
            last_abs_index = i
    
    # If no absolute path found, join all parts normally
    if last_abs_index == -1:
        result_parts = []
        for p in paths:
            if p:  # Only process non-empty paths
                result_parts.append(p)
        return "/".join(result_parts)
    
    # If there's an absolute path, start from it and ignore previous parts
    result_parts = []
    for i in range(last_abs_index, len(paths)):
        p = paths[i]
        if p:  # Only process non-empty paths
            result_parts.append(p)
    
    # Join the parts starting from the last absolute path
    if not result_parts:
        return "/"
    
    # If the first part is already absolute, we don't need to add a leading slash
    if result_parts[0].startswith('/'):
        joined_path = "/".join(result_parts)
    else:
        # If the first part is relative, join with leading slash
        joined_path = "/" + "/".join(result_parts)
    
    # Normalize the resulting path to remove redundant separators and up-level references
    return normpath(joined_path)
