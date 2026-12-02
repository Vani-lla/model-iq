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
                # Resolve clear tags from both existing and new values before combining
                existing_value = result[key]
                new_value = value
                
                # Handle the case where we might have ClearedValue wrappers
                # This is a simplified approach - in practice, _fix_clear_tags would 
                # be applied to the entire structure, but here we handle it per-key
                if isinstance(existing_value, ClearedValue):
                    existing_value = existing_value.value
                if isinstance(new_value, ClearedValue):
                    new_value = new_value.value
                    
                # Use the appropriate combiner function
                if key in combiners:
                    combiner = combiners[key]
                    result[key] = combiner(existing_value, new_value)
                else:
                    # Default to combining values (last one wins)
                    result[key] = new_value
            else:
                result[key] = value
                
    return result
