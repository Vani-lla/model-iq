def update(self, items=(), **kwds):
    """
    Update the SqliteDict instance with new key-value pairs.

    Can be called with:
    - A dictionary
    - An iterable of key-value pairs (e.g., tuples)
    - Keyword arguments

    Examples:
    >>> mydict.update({'a': 1, 'b': 2})
    >>> mydict.update([('a', 3), ('b', 4)])
    >>> mydict.update(a=5, b=6)
    """
    if self.flag == 'r':
        raise RuntimeError('Refusing to write to read-only SqliteDict')

    # Handle dictionary-like objects and iterables of pairs
    if hasattr(items, 'items'):
        # Dictionary-like object
        items = items.items()
    elif hasattr(items, '__iter__') and not isinstance(items, (str, bytes)):
        # Iterable of key-value pairs
        pass
    else:
        # If items is not iterable or is a string/bytes, treat as single item
        # This case should not happen in normal usage but we handle it gracefully
        raise TypeError("update() argument must be a dict-like object or an iterable of pairs")

    # Process all key-value pairs from items
    for key, value in items:
        # Encode keys and values using instance's encode methods
        encoded_key = self.encode_key(key)
        encoded_value = self.encode(value)
        ADD_ITEM = 'REPLACE INTO "%s" (key, value) VALUES (?,?)' % self.tablename
        self.conn.execute(ADD_ITEM, (encoded_key, encoded_value))

    # Handle keyword arguments
    for key, value in kwds.items():
        # Encode keys and values using instance's encode methods
        encoded_key = self.encode_key(key)
        encoded_value = self.encode(value)
        ADD_ITEM = 'REPLACE INTO "%s" (key, value) VALUES (?,?)' % self.tablename
        self.conn.execute(ADD_ITEM, (encoded_key, encoded_value))

    if self.autocommit:
        self.commit()
