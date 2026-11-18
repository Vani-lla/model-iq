def check_dict_case(d):
    if not d:
        return False
    keys = list(d.keys())
    all_lower = all(key.islower() for key in keys if isinstance(key, str))
    all_upper = all(key.isupper() for key in keys if isinstance(key, str))
    return all_lower or all_upper
