def combine_opts(combiners, *opts_list):
    """Combine multiple dictionaries of options into a single dictionary,
    merging their keys and values.

    For each key present in the input dictionaries, combine its values using
    a specific combiner function provided in a mapping; if no specific function
    is provided for a key, use a default combining function (combine_values).

    If any input dictionary is an instance of ClearedValue, raise a TypeError
    and do not proceed with combination.

    Before combining values for each key, resolve any "clear tags" present in
    the list of values associated with that key.
    """
    # Check for ClearedValue instances in input dictionaries
    for opts in opts_list:
        if isinstance(opts, ClearedValue):
            raise TypeError("Cannot combine_opts with ClearedValue")
        if opts:
            # Check each value in the dictionary
            for value in opts.values():
                if isinstance(value, ClearedValue):
                    raise TypeError("Cannot combine_opts with ClearedValue")

    # Collect all unique keys from all option dictionaries
    all_keys = set()
    for opts in opts_list:
        if opts:
            all_keys.update(opts.keys())

    # For each key, combine its values using the appropriate combiner
    result = {}
    for key in all_keys:
        # Gather all values for this key from the input dictionaries
        values = []
        for opts in opts_list:
            if opts and key in opts:
                values.append(opts[key])

        # Resolve clear tags in the list of values
        resolved_values = _resolve_clear_tags_in_list(values)

        # Get the combiner function for this key, or use default
        combiner = combiners.get(key, combine_values)

        # Apply the combiner to all values for this key
        result[key] = combiner(*resolved_values)

    return result
