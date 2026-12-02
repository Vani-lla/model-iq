def research(root, query=lambda p, k, v: True, reraise=False):
    """
    Search through a nested data structure and return all values that match
    a specified condition, along with their paths.

    Args:
        root: The root of the nested data structure to search
        query: A function that takes (path, key, value) and returns True/False
               for whether to include the value in results. Defaults to including
               all values.
        reraise: If True, re-raises exceptions during traversal instead of
                 silently continuing

    Returns:
        A list of tuples (path, value) for each matching value in the data structure
    """
    results = []

    def _research(obj, path=()):
        try:
            if hasattr(obj, 'items'):  # dict-like
                for k, v in obj.items():
                    current_path = path + (k,)
                    if query(current_path, k, v):
                        results.append((current_path, v))
                    _research(v, current_path)
            elif hasattr(obj, '__iter__') and not isinstance(obj, (str, bytes)):
                # list-like
                for i, item in enumerate(obj):
                    current_path = path + (i,)
                    if query(current_path, i, item):
                        results.append((current_path, item))
                    _research(item, current_path)
            else:
                # scalar value
                if path and query(path, path[-1], obj):
                    results.append((path, obj))
        except Exception as e:
            if reraise:
                raise
            # Silently ignore errors during traversal

    _research(root)
    return results
