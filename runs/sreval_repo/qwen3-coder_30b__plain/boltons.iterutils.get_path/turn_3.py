def get_path(root, path, default=None):
    if isinstance(path, str):
        path = path.split('.')
    
    # Handle empty path case
    if not path or (len(path) == 1 and path[0] == ''):
        return root
        
    cur = root
    for seg in path:
        try:
            cur = cur[seg]
        except (KeyError, IndexError):
            try:
                seg = int(seg)
                cur = cur[seg]
            except (ValueError, KeyError, IndexError, TypeError):
                return default
        except TypeError:
            try:
                seg = int(seg)
                cur = cur[seg]
            except (ValueError, KeyError, IndexError, TypeError):
                return default
    return cur
