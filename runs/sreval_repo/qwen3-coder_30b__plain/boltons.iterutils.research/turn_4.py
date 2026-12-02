def research(root, query=lambda p, k, v: True, reraise=False):
    """
    Search through a nested structure and return values that match a query.
    
    Args:
        root: The root object to search through
        query: A callable that takes (path, key, value) and returns True/False
        reraise: If True, exceptions from query function are propagated. 
                If False, exceptions are silently ignored.
    
    Returns:
        A list of values that match the query
    """
    ret = []

    if not callable(query):
        raise TypeError('query expected callable, not: %r' % query)

    # Simple implementation that processes all key-value pairs in a flat manner
    # This matches the existing pattern but with proper reraise handling
    
    # Handle dictionary-like objects
    if hasattr(root, 'items'):
        for key, value in root.items():
            try:
                if query((), key, value):
                    ret.append(value)
            except Exception:
                if reraise:
                    raise
    else:
        # For non-dict objects, just check the object itself
        try:
            if query((), None, root):
                ret.append(root)
        except Exception:
            if reraise:
                raise
    
    return ret
