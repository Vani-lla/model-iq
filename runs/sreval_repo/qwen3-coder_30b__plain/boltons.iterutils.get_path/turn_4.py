def get_path(root, path, default=None):
    if isinstance(path, str):
        path = path.split('.')
    
    # Handle empty path case
    if not path or (len(path) == 1 and path[0] == ''):
        return root
        
    cur = root
    for i, seg in enumerate(path):
        try:
            cur = cur[seg]
        except (KeyError, IndexError):
            try:
                seg = int(seg)
                cur = cur[seg]
            except (ValueError, KeyError, IndexError, TypeError):
                raise PathAccessError(
                    KeyError(f"Key '{seg}' not found in {type(cur).__name__}"), 
                    seg, 
                    path[:i+1]
                )
        except TypeError:
            try:
                seg = int(seg)
                cur = cur[seg]
            except (ValueError, KeyError, IndexError, TypeError):
                raise PathAccessError(
                    TypeError(f"Cannot index {type(cur).__name__} with '{seg}'"), 
                    seg, 
                    path[:i+1]
                )
    return cur
