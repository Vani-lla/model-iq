def update(self, iterable, **kw):
    if isinstance(iterable, ManyToMany):
        # Optimize for ManyToMany instances - directly merge data and inverse data
        for key, vals in iterable.items():
            self[key] = vals
    elif hasattr(iterable, 'items') and callable(getattr(iterable, 'items')):
        # Handle dict-like objects (has .items() method)
        keys_vals = list(iterable.items())
    elif hasattr(iterable, 'keys') and callable(getattr(iterable, 'keys')):
        # Handle dictionary-like objects (has .keys() method but not necessarily .items())
        keys_vals = [(key, iterable[key]) for key in iterable.keys()]
    else:
        # Handle iterables of key-value pairs (including lists of tuples)
        keys_vals = list(iterable)

    # Handle keyword arguments
    keys_vals.extend(kw.items())

    for key, vals in keys_vals:
        self[key] = vals
