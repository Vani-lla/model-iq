def research(root, query=lambda p, k, v: True, reraise=False):
    """Search through a nested data structure and return all values that match
    a specified condition.

    The *query* function is called for every item in *root*. It must accept
    three positional arguments: *path*, *key*, and *value*. *path* is simply a
    tuple of parents' keys. *query* should return a boolean indicating whether
    the value matches the condition. If *query* is not provided, all values are
    returned.

    >>> root = {'a': [1, 2], 'b': {'c': 3, 'd': [4, 5]}}
    >>> research(root)
    [1, 2, 3, 4, 5]
    >>> research(root, query=lambda p, k, v: isinstance(v, int) and v > 3)
    [4, 5]

    Args:
        root: The target object to traverse.
        query (callable): A function that takes (path, key, value) and returns
            True if the value should be included in the results.
        reraise (bool): If True, exceptions raised by *query* will be re-raised.
            If False, items causing exceptions will be skipped.

    Returns:
        list: A list of values that match the query condition.
    """
    results = []
    
    def visit(path, key, value):
        try:
            if query(path, key, value):
                results.append(value)
        except Exception:
            if reraise:
                raise
            # If reraise is False, we simply skip the item that caused the error
        return True
    
    # Use remap to traverse the structure and collect matching values
    remap(root, visit=visit, reraise_visit=False)
    
    return results
