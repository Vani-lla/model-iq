def dict_subset(d, keys):
    result = {}
    for key in keys:
        if '.' in key:
            field, remaining = key.split('.', 1)
            if field in d:
                if isinstance(d[field], dict):
                    # If parent is a dict, recursively process the nested structure
                    nested = dict_subset(d[field], [remaining])
                    if field in result:
                        if isinstance(result[field], dict):
                            for k, v in nested.items():
                                if k in result[field]:
                                    if isinstance(result[field][k], dict) and isinstance(v, dict):
                                        result[field][k].update(v)
                                    else:
                                        result[field][k] = v
                                else:
                                    result[field][k] = v
                        else:
                            result[field] = nested
                    else:
                        result[field] = nested
                else:
                    # If parent is not a dict, include the entire value without further nesting
                    # This handles cases like 'a.b' where 'a' exists but is not a dict
                    result[field] = d[field]
        elif key in d:
            result[key] = d[key]
    return result
