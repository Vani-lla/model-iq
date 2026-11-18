import re

def check_dict_case(dict):
    if not dict:
        return False
    keys = dict.keys()
    if not all(isinstance(key, str) for key in keys):
        return False
    if re.match(r'^[a-z]+$', str(keys)[1:-1]) or re.match(r'^[A-Z]+$', str(keys)[1:-1]):
        return True
    return False