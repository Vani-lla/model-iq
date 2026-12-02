def iterate_flattened_separately(dictionary, manually_sorted_keys=None):
    manually_sorted_keys = manually_sorted_keys or []

    # First, yield manually sorted keys in order
    for key in manually_sorted_keys:
        if key in dictionary:
            value = dictionary[key]
            if isinstance(value, dict) and value:
                yield key, PATHCHANGE
                for k, v in iterate_flattened_separately(value):
                    yield k, v
            else:
                yield key, value

    # Then separate remaining keys into non-dict values and dict values
    remaining_keys = [k for k in dictionary.keys() if k not in manually_sorted_keys]

    # Separate non-dictionary and dictionary keys
    non_dict_keys = []
    dict_keys = []
    for key in remaining_keys:
        value = dictionary[key]
        if isinstance(value, dict) and value:
            dict_keys.append(key)
        else:
            non_dict_keys.append(key)

    # Yield non-dictionary values first (sorted by key)
    for key in sorted(non_dict_keys):
        yield key, dictionary[key]

    # Then yield dictionary values (sorted by key)
    for key in sorted(dict_keys):
        value = dictionary[key]
        yield key, PATHCHANGE
        for k, v in iterate_flattened_separately(value):
            yield k, v
