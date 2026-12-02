def get_or_create(self, request, creator=None):
    """
    Retrieve a value from the cache using a given request key.

    If the value does not exist in the cache, create it using the
    provided creator function or the stored creator function.

    :param request: The request object to use as cache key
    :param creator: Function to create the value if not found in cache
    :return: The cached or newly created value
    """
    # Try to get the value from cache first
    value = self.get(request, self.NO_VALUE)

    # If value is not in cache, create it
    if value is self.NO_VALUE:
        # Determine which creator function to use
        if creator is None:
            creator = self._creator

        if creator is None:
            raise ValueError("No creator function provided")

        # Create the value using the creator function
        value = creator(request)

        # Store the created value in cache
        self.set(request, value)

    return value
