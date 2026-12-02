def research(root, query=lambda p, k, v: True, reraise=False):
    """
    Search through a nested data structure and return all values that match
    a specified condition.

    The function traverses the data structure recursively, applying the query
    function to each (path, key, value) tuple. If the query returns True,
    the value is included in the results.

    Args:
        root: The root of the data structure to search
        query: A function that takes (path, key, value) and returns True/False
        reraise: Whether to re-raise exceptions during traversal

    Returns:
        A list of values that match the query condition
    """
    results = []

    def _research_helper(obj, path=()):
        try:
            if hasattr(obj, 'items'):  # dict-like
                for key, value in obj.items():
                    new_path = path + (key,)
                    if query(new_path, key, value):
                        results.append(value)
                    _research_helper(value, new_path)
            elif is_iterable(obj) and not isinstance(obj, basestring):  # iterable but not string
                for i, item in enumerate(obj):
                    new_path = path + (i,)
                    if query(new_path, i, item):
                        results.append(item)
                    _research_helper(item, new_path)
            else:  # scalar value
                if query(path, None, obj):
                    results.append(obj)
        except Exception as e:
            if reraise:
                raise
            # Silently ignore errors when reraise=False

    _research_helper(root)
    return results
