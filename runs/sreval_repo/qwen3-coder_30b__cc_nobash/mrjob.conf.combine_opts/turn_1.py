def combine_opts(combiners, *opts_list):
    """Combine multiple dictionaries of options into a single dictionary,
    merging their keys and values."""
    result = {}
    for opts in opts_list:
        if opts:
            result.update(opts)
    return result
