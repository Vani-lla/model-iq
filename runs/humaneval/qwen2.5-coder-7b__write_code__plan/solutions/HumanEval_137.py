def compare_one(a, b):
    # Convert both inputs to strings for uniform processing
    str_a = str(a)
    str_b = str(b)

    # Replace any commas in the strings with dots to handle different decimal separators
    str_a = str_a.replace(',', '.').replace('.', '', 1)
    str_b = str_b.replace(',', '.').replace('.', '', 1)

    # Convert the strings to floats for comparison
    float_a = float(str_a)
    float_b = float(str_b)

    # Compare the two floats
    if float_a > float_b:
        return a
    elif float_b > float_a:
        return b
    else:
        return None