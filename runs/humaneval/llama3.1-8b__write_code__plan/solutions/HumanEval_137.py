import re

def compare_one(a, b):
    def convert_to_float(s):
        s = s.replace(',', '.').replace('.', '')
        return float(s)

    if isinstance(a, str) and isinstance(b, str):
        return max(a, b)
    elif isinstance(a, str):
        a = convert_to_float(a)
        return max(a, b)
    elif isinstance(b, str):
        b = convert_to_float(b)
        return max(a, b)
    else:
        return max(a, b)
