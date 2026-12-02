def update(self, iterable, **kw):
    if hasattr(iterable, 'items'):
        # Handle dict-like objects
        keys_vals = list(iterable.items())
    else:
        # Handle iterables of key-value pairs
        keys_vals = list(iterable)

    # Handle keyword arguments
    keys_vals.extend(kw.items())

    for key, vals in keys_vals:
        self[key] = vals
