def check_dict_case(dict):
    if not dict:
        return False

    all_lower = True
    all_upper = True

    for key in dict.keys():
        if not isinstance(key, str):
            return False
        if key.islower():
            all_upper = False
        elif key.isupper():
            all_lower = False

    return all_lower or all_upper