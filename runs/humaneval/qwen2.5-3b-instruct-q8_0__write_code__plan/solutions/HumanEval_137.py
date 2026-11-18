def compare_one(a, b):
    def convert_to_common_type(value):
        if isinstance(value, str):
            return float(value.replace(',', '.'))
        return value

    a_converted = convert_to_common_type(a)
    b_converted = convert_to_common_type(b)

    if a_converted == b_converted:
        return None
    elif a_converted > b_converted:
        return a
    else:
        return b