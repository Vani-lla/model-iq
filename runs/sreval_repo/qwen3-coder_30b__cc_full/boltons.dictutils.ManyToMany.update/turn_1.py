def update(self, iterable):
    """Add items from a dictionary or iterable, overwriting values under an existing key.
    """
    if hasattr(iterable, 'items'):
        for k, v in iterable.items():
            self.add(k, v)
    else:
        for k, v in iterable:
            self.add(k, v)
