def dict_subset(d, keys):
    result = {}
    for key in keys:
        if '.' in key:
            field, remaining = key.split('.', 1)
            if field in d:
                if isinstance(d[field], dict):
                    nested = dict_subset(d[field], [remaining])
                    if field in result:
                        # Merge nested dictionaries properly
                        if isinstance(result[field], dict):
                            result[field].update(nested)
                        else:
                            result[field] = nested
                    else:
                        result[field] = nested
                else:
                    result[field] = d[field]
        elif key in d:
            result[key] = d[key]
    return result
