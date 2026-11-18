def check_dict_case(dict):
    if not isinstance(dict, dict) or len(dict) == 0:
        return False
    keys = list(dict.keys())
    if keys[0].islower():
        return all(key.islower() for key in keys)
    elif keys[0].isupper():
        return all(key.isupper() for key in keys)
    else:
        return False