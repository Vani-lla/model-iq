def get_or_create(self, request, creator=None):
    """
    Retrieve a value from the cache using a given request key.

    If the value does not exist in the cache, compute it using the
    provided creator function or the stored creator function.

    :param request: The request object to use as cache key
    :param creator: Function to compute the value if not found in cache
    :return: The cached or newly computed value
    """
    # Try to get the value from cache first
    value = self.get(request, self.NO_VALUE)

    # If value is not in cache, compute it
    if value is self.NO_VALUE:
        # Determine which creator function to use
        if creator is None:
            creator = self._creator

        if creator is None:
            raise ValueError("No creator function provided")

        # Compute the value using the creator function
        value = creator(request)

        # Store the computed value in cache
        self.set(request, value)

    return value
