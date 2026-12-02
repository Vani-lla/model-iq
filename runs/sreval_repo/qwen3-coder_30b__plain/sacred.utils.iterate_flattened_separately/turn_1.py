def iterate_flattened_separately(dictionary, manually_sorted_keys=None):
    """
    Recursively iterate over all items in a dictionary and yield each key-value pair.
    
    This function traverses nested dictionaries recursively and yields all key-value
    pairs in a flattened manner. It handles the case where keys might be sorted
    manually according to a provided order.
    
    Parameters
    ----------
    dictionary : dict
        The dictionary to iterate over
    manually_sorted_keys : list, optional
        A list of keys that should be processed in a specific order
        
    Yields
    ------
    tuple
        Key-value pairs (key, value) from the dictionary
    """
    if not isinstance(dictionary, collections.abc.Mapping):
        return
    
    # Get all keys from the dictionary
    keys = list(dictionary.keys())
    
    # If manually_sorted_keys is provided, sort keys accordingly
    if manually_sorted_keys is not None:
        # Create a mapping of key positions for manual sorting
        key_positions = {key: i for i, key in enumerate(manually_sorted_keys)}
        
        # Sort keys with manually specified keys first, then alphabetically
        keys.sort(key=lambda k: (key_positions.get(k, len(manually_sorted_keys)), str(k)))
    
    # Iterate through sorted keys
    for key in keys:
        value = dictionary[key]
        
        # If the value is a mapping, recursively iterate
        if isinstance(value, collections.abc.Mapping):
            yield from iterate_flattened_separately(value, manually_sorted_keys)
        else:
            yield (key, value)
