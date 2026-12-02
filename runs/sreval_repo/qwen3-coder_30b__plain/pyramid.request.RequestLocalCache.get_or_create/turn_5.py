def get_or_create(self, request, creator=None):
    if creator is None:
        creator = self._creator
        if creator is None:
            raise ValueError(
                'no creator function has been registered with the '
                'cache or supplied to "get_or_create"'
            )
    
    # Check if value already exists in cache
    if request in self._store:
        return self._store[request]
    
    # Compute the value using the creator function
    value = creator(request)
    
    # Store the result in the cache before returning it
    self._store[request] = value
    
    return value
