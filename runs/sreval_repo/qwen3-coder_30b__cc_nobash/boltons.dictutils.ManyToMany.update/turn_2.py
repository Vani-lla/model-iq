def update(self, iterable, **kw):
    if isinstance(iterable, ManyToMany):
        # Optimize for ManyToMany instances - directly merge data and inverse data
        for key, vals in iterable.items():
            self[key] = vals
    elif hasattr(iterable, 'items'):
        # Handle dict-like objects
        keys_vals = list(iterable.items())
    else:
        # Handle iterables of key-value pairs
        keys_vals = list(iterable)

    # Handle keyword arguments
    keys_vals.extend(kw.items())

    for key, vals in keys_vals:
        self[key] = vals
