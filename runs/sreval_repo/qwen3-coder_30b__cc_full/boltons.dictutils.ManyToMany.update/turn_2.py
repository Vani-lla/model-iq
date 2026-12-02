def update(self, iterable):
    """Add items from a dictionary or iterable, overwriting values under an existing key.
    """
    if isinstance(iterable, ManyToMany):
        # Handle merging with another ManyToMany instance
        for k, v in iterable.iteritems():
            self.add(k, v)
    elif hasattr(iterable, 'items'):
        for k, v in iterable.items():
            self.add(k, v)
    else:
        for k, v in iterable:
            self.add(k, v)
