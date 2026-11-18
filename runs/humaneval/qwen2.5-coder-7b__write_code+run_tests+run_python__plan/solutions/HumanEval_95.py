def check_dict_case(dictionary):
    if not dictionary:
        return False

    all_lower = False
    all_upper = False

    for key in dictionary.keys():
        if not isinstance(key, str):
            return False
        if key.islower():
            all_lower = True
        elif key.isupper():
            all_upper = True
        else:
            return False

    if all_lower and all_upper:
        return False
    return all_lower or all_upper