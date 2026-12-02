def iterate_flattened_separately(dictionary, manually_sorted_keys=None):
    """
    Recursively iterate over the items of a dictionary and yield each key-value pair.

    If manually_sorted_keys is provided, keys are yielded in that order first,
    followed by remaining keys in the order: non-dictionary values (sorted),
    then dictionary values (sorted).

    Before descending into any non-empty sub-dictionary, yields the current key
    with a special path change token as its value.
    """
    if manually_sorted_keys is None:
        # No manual sorting, just use normal iteration
        for key in sorted(dictionary.keys()):
            value = dictionary[key]
            if isinstance(value, dict) and value:
                yield key, PATHCHANGE
                for k, v in iterate_flattened_separately(value):
                    yield k, v
            else:
                yield key, value
    else:
        # Use manually sorted keys first
        seen_keys = set()

        # Yield keys in manually sorted order first
        for key in manually_sorted_keys:
            if key in dictionary:
                value = dictionary[key]
                if isinstance(value, dict) and value:
                    yield key, PATHCHANGE
                    for k, v in iterate_flattened_separately(value):
                        yield k, v
                else:
                    yield key, value
                seen_keys.add(key)

        # Then separate remaining keys into non-dict values and dict values
        non_dict_keys = []
        dict_keys = []

        for key in sorted(dictionary.keys()):
            if key not in seen_keys:
                value = dictionary[key]
                if isinstance(value, dict) and value:
                    dict_keys.append(key)
                else:
                    non_dict_keys.append(key)

        # Yield non-dictionary values first (sorted by key)
        for key in non_dict_keys:
            yield key, dictionary[key]

        # Then yield dictionary values (sorted by key)
        for key in dict_keys:
            value = dictionary[key]
            yield key, PATHCHANGE
            for k, v in iterate_flattened_separately(value):
                yield k, v
