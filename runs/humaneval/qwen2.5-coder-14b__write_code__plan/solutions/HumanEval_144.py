def simplify(x, n):
    # Step 1: Parse the input strings to extract the numerators and denominators
    num_x, denom_x = map(int, x.split('/'))
    num_n, denom_n = map(int, n.split('/'))
    
    # Step 2: Multiply the numerators together and the denominators together
    result_num = num_x * num_n
    result_denom = denom_x * denom_n
    
    # Step 3: Check if the resulting fraction is a whole number
    if result_num % result_denom == 0:
        return True
    else:
        return False