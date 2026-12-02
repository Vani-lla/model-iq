def update(self, iterable):
    """
    Update the ManyToMany instance by adding key-value pairs from an iterable.
    
    Args:
        iterable: An iterable of key-value pairs (e.g., list of tuples, dict, etc.)
    """
    if hasattr(iterable, 'items'):
        # Handle dict-like objects
        for key, value in iterable.items():
            self.add(key, value)
    else:
        # Handle other iterables (list of tuples, etc.)
        for key, value in iterable:
            self.add(key, value)
