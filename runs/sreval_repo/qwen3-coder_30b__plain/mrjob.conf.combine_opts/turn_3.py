def combine_opts(combiners, *opts_list):
    """Combine multiple dictionaries of options into a single dictionary.
    
    :param combiners: A dictionary mapping option names to combiner functions
    :param opts_list: One or more dictionaries containing options to combine
    :return: A single dictionary with combined options
    """
    if not opts_list:
        return {}
        
    # Check if any input dictionary is a ClearedValue instance
    for opts in opts_list:
        if isinstance(opts, ClearedValue):
            raise TypeError("Input dictionaries cannot be instances of ClearedValue")
        
    # Start with the first dictionary
    result = dict(opts_list[0])
    
    # Combine with each subsequent dictionary
    for opts in opts_list[1:]:
        if opts is None:
            continue
            
        for key, value in opts.items():
            if key in result:
                # Use the appropriate combiner function
                if key in combiners:
                    combiner = combiners[key]
                    result[key] = combiner(result[key], value)
                else:
                    # Default to combining values (last one wins)
                    result[key] = value
            else:
                result[key] = value
                
    return result
