def iterate_flattened_separately(dictionary, manually_sorted_keys=None):
    """
    Iterate over a nested dictionary and yield key-value pairs where the key 
    represents the full dotted path to each leaf value.
    
    Parameters
    ----------
    dictionary : dict
        The nested dictionary to iterate over
    manually_sorted_keys : list, optional
        A list of keys that should be processed in a specific order
        
    Yields
    ------
    tuple
        (key_path, value) where key_path is the dotted path to the leaf value
    """
    manually_sorted_keys = manually_sorted_keys or []
    
    # Create a set of manually sorted keys for quick lookup
    manually_sorted_set = set(manually_sorted_keys)
    
    # Process manually sorted keys first in exact order
    for key in manually_sorted_keys:
        if key in dictionary:
            value = dictionary[key]
            if isinstance(value, collections.abc.Mapping) and value:
                # Yield the current key with PATHCHANGE token before descending
                yield key, PATHCHANGE
                # If it's a non-empty mapping, recursively process its items
                for sub_key, sub_value in iterate_flattened_separately(value, manually_sorted_keys):
                    yield f"{key}.{sub_key}", sub_value
            else:
                # It's a leaf node
                yield key, value
    
    # Separate remaining keys into non-dictionary values and dictionary values
    remaining_keys = [k for k in dictionary.keys() if k not in manually_sorted_set]
    
    # Sort keys: first non-dictionary values, then dictionary values
    non_dict_keys = []
    dict_keys = []
    
    for key in remaining_keys:
        value = dictionary[key]
        if isinstance(value, collections.abc.Mapping) and value:
            dict_keys.append(key)
        else:
            non_dict_keys.append(key)
    
    # Sort both lists
    non_dict_keys.sort()
    dict_keys.sort()
    
    # Process non-dictionary values first (sorted by key)
    for key in non_dict_keys:
        value = dictionary[key]
        yield key, value
    
    # Then process dictionary values (sorted by key)
    for key in dict_keys:
        value = dictionary[key]
        if isinstance(value, collections.abc.Mapping) and value:
            # Yield the current key with PATHCHANGE token before descending
            yield key, PATHCHANGE
            # If it's a non-empty mapping, recursively process its items
            for sub_key, sub_value in iterate_flattened_separately(value, manually_sorted_keys):
                yield f"{key}.{sub_key}", sub_value
        else:
            # It's a leaf node
            yield key, value
