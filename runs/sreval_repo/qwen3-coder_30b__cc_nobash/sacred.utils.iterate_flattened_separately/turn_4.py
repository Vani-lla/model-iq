def iterate_flattened_separately(dictionary, manually_sorted_keys=None):
    """
    Recursively iterate over the items of a dictionary and yield each key-value pair.

    If manually_sorted_keys is provided, keys are yielded in that order first,
    followed by remaining keys in sorted order.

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

        # Then yield remaining keys in sorted order
        for key in sorted(dictionary.keys()):
            if key not in seen_keys:
                value = dictionary[key]
                if isinstance(value, dict) and value:
                    yield key, PATHCHANGE
                    for k, v in iterate_flattened_separately(value):
                        yield k, v
                else:
                    yield key, value
