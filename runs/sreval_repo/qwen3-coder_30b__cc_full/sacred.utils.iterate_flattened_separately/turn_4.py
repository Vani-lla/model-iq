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

    # Then yield remaining keys in alphabetical order
    remaining_keys = [k for k in dictionary.keys() if k not in manually_sorted_keys]
    for key in sorted(remaining_keys):
        value = dictionary[key]
        if isinstance(value, dict) and value:
            yield key, PATHCHANGE
            for k, v in iterate_flattened_separately(value):
                yield k, v
        else:
            yield key, value
