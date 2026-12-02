def update(self, items=(), **kwds):
    if self.flag == 'r':
        raise RuntimeError('Refusing to update read-only SqliteDict')

    # Handle dictionary or other mapping objects
    if hasattr(items, 'items'):
        for key, value in items.items():
            self[key] = value
    # Handle iterables of pairs (like lists of tuples)
    elif hasattr(items, '__iter__'):
        for key, value in items:
            self[key] = value
    # Handle keyword arguments
    for key, value in kwds.items():
        self[key] = value
