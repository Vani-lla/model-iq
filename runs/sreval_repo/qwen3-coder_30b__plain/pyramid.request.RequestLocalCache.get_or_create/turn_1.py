def get_or_create(self, request, creator=None):
    """
    Retrieve a value from the cache using a given request key.
    
    If the value is not in the cache, create it using the provided creator function
    or the cached creator function, then store and return it.
    
    Args:
        request: The request object to use as cache key
        creator: Optional creator function to generate the value if not cached
        
    Returns:
        The cached or newly created value
    """
    if creator is None:
        creator = self._creator
        
    if creator is None:
        raise ValueError("No creator function provided")
        
    try:
        return self._store[request]
    except KeyError:
        value = creator(request)
        self._store[request] = value
        return value
