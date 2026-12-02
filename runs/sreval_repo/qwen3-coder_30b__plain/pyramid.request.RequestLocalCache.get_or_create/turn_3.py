def get_or_create(self, request, creator=None):
    result = self._store.get(request, self.NO_VALUE)
    if result is self.NO_VALUE:
        func = creator or self._creator
        if func is None:
            raise ValueError(
                'no creator function has been registered with the '
                'cache or supplied to "get_or_create"'
            )
        result = func(request)
        self._store[request] = result
    return result
