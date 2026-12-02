def update(self, iterable):
    """
    Update the ManyToMany instance by adding key-value pairs from an iterable.
    
    Args:
        iterable: An iterable of key-value pairs (e.g., list of tuples, dict, etc.)
    """
    if isinstance(iterable, ManyToMany):
        # Handle ManyToMany instances - merge both data and inverse data
        for key, values in iterable.data.items():
            if key in self.data:
                # Combine values for shared keys
                self.data[key].update(values)
            else:
                # Add new key with its values
                self.data[key] = set(values)
            
            # Update inverse mapping
            for value in values:
                if value not in self.inv.data:
                    self.inv.data[value] = set()
                self.inv.data[value].add(key)
    elif hasattr(iterable, 'items'):
        # Handle dict-like objects
        for key, value in iterable.items():
            self.add(key, value)
    else:
        # Handle other iterables (list of tuples, etc.)
        for key, value in iterable:
            self.add(key, value)
