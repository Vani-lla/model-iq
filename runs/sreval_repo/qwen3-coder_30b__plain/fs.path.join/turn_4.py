def join(*paths):
    if not paths:
        return ""
    
    # Handle the case where we have only one path
    if len(paths) == 1:
        path = paths[0]
        if not path:
            return ""
        
        # Normalize the path
        parts = []
        components = path.split('/')
        
        for component in components:
            if component == '.' or component == '':
                continue
            elif component == '..':
                if parts:
                    parts.pop()
                else:
                    raise ValueError("Path goes above root")
            else:
                parts.append(component)
        
        if path.startswith('/'):
            return '/' + '/'.join(parts) if parts else '/'
        else:
            result = '/'.join(parts)
            if not result and not path.startswith('/'):
                return "."
            return result
    
    # Handle multiple paths - join them properly
    # First, find the last absolute path to determine if result should be absolute
    last_absolute_index = -1
    for i in range(len(paths) - 1, -1, -1):
        if paths[i] and paths[i].startswith('/'):
            last_absolute_index = i
            break
    
    # If no absolute path found, treat as relative
    is_absolute = last_absolute_index != -1
    
    # Collect all components from all paths
    all_components = []
    
    for i, path in enumerate(paths):
        if not path:
            continue
            
        # Split the path into components
        components = path.split('/')
        
        # If this is an absolute path (and not the first one), start fresh
        if i > 0 and path.startswith('/'):
            all_components = []
            
        # Process components
        for component in components:
            if component == '.' or component == '':
                continue
            elif component == '..':
                if all_components:
                    all_components.pop()
                else:
                    # If we're at the root and trying to go up, raise an error
                    if not is_absolute or i > 0:
                        raise ValueError("Path goes above root")
            else:
                all_components.append(component)
    
    # Construct the result
    if is_absolute:
        if not all_components:
            return '/'
        return '/' + '/'.join(all_components)
    else:
        if not all_components:
            return '.'
        return '/'.join(all_components)
