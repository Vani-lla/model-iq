def compare_one(a, b):
    def convert_to_float(value):
        if isinstance(value, str):
            value = value.replace(',', '.')
        return float(value)

    float_a = convert_to_float(a)
    float_b = convert_to_float(b)

    if float_a == float_b:
        return None
    elif float_a > float_b:
        return a
    else:
        return b