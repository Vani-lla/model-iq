def combine_opts(combiners, *opts_list):
    """Combine multiple dictionaries of options into a single dictionary,
    merging their keys and values.

    For each key present in the input dictionaries, combine its values using
    a specific combiner function provided in a mapping; if no specific function
    is provided for a key, use a default combining function (combine_values).
    """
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

        # Get the combiner function for this key, or use default
        combiner = combiners.get(key, combine_values)

        # Apply the combiner to all values for this key
        result[key] = combiner(*values)

    return result
