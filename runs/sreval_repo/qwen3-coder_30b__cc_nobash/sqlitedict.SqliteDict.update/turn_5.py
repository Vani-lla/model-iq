def update(self, items=(), **kwds):
    if self.flag == 'r':
        raise RuntimeError('Refusing to update read-only SqliteDict')

    # Convert keyword arguments to a list of (key, value) pairs
    kw_items = list(kwds.items())

    # Handle dictionary or other mapping objects
    if hasattr(items, 'items'):
        all_items = list(items.items()) + kw_items
    # Handle iterables of pairs (like lists of tuples)
    elif hasattr(items, '__iter__'):
        all_items = list(items) + kw_items
    else:
        all_items = kw_items

    # Process all items using the same logic
    for key, value in all_items:
        encoded_key = self.encode_key(key)
        encoded_value = self.encode(value)
        self[encoded_key] = encoded_value

    # Commit if autocommit is enabled
    if self.autocommit:
        self.commit()
