import re

def compare_one(a, b):
    def convert_to_float(s):
        return float(re.sub('[.,]', '', s))

    if isinstance(a, str) and isinstance(b, str):
        return max(a, b)
    elif isinstance(a, str):
        return convert_to_float(a) if convert_to_float(a) > b else b
    elif isinstance(b, str):
        return a if a > convert_to_float(b) else convert_to_float(b)
    else:
        return a if a > b else b

    return None