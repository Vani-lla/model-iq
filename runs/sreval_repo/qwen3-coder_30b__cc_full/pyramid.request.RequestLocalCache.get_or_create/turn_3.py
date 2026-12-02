def get_or_create(self, request, creator=None):
    """
    Retrieve a value from the cache using a given request key.

    If the key doesn't exist in the cache, compute a new value using the
    provided creator function and store it in the cache.

    Args:
        request: The request object to use as a cache key
        creator: A callable that creates the value if it doesn't exist in cache.
                 If not provided, uses the creator passed during initialization.

    Returns:
        The cached value or a newly computed value
    """
    # Try to get the value from cache first
    value = self.get(request, self.NO_VALUE)

    # If value exists in cache, return it
    if value is not self.NO_VALUE:
        return value

    # If no value in cache, compute one using the creator function
    if creator is None:
        creator = self._creator

    if creator is None:
        raise ValueError("No creator function provided")

    value = creator(request)
    self.set(request, value)
    return value
