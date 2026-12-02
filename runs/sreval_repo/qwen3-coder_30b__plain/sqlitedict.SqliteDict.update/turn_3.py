def update(self, items=(), **kwds):
    """
    Update the SqliteDict instance with new key-value pairs provided as either 
    a dictionary, iterable of pairs, or keyword arguments.
    
    This method allows updating the dictionary with multiple key-value pairs at once.
    It supports three different input types:
    1. A dictionary
    2. An iterable of key-value pairs (e.g., list of tuples)
    3. Keyword arguments
    
    Examples:
        >>> mydict = SqliteDict('some.db')
        >>> mydict.update({'a': 1, 'b': 2})
        >>> mydict.update([('c', 3), ('d', 4)])
        >>> mydict.update(e=5, f=6)
    
    Args:
        items: A dictionary or iterable of key-value pairs to update with
        **kwds: Keyword arguments representing key-value pairs to update with
    
    Raises:
        RuntimeError: If trying to update a read-only SqliteDict
    """
    if self.flag == 'r':
        raise RuntimeError('Refusing to update read-only SqliteDict')

    # Handle dictionary input
    if hasattr(items, 'items'):
        items = items.items()
    
    # Process all key-value pairs from items and kwds
    for key, value in list(items) + list(kwds.items()):
        # Encode key and value before storing
        encoded_key = self.encode_key(key)
        encoded_value = self.encode(value)
        self[encoded_key] = encoded_value
    
    if self.autocommit:
        self.commit()
