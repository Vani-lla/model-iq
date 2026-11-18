def compare_one(a, b):
    # Convert both inputs to strings for uniform processing
    a_str = str(a)
    b_str = str(b)

    # Replace any commas in the strings with dots to handle different decimal separators
    a_str = a_str.replace(',', '.').replace('.', '', 1)
    b_str = b_str.replace(',', '.').replace('.', '', 1)

    # Convert the strings to floats for comparison
    a_float = float(a_str)
    b_float = float(b_str)

    # Compare the two floats
    if a_float > b_float:
        return a
    elif b_float > a_float:
        return b
    else:
        return None