def simplify(x, n):
    # Parse the input strings to extract the numerators and denominators
    num1, denom1 = map(int, x.split('/'))
    num2, denom2 = map(int, n.split('/'))
    
    # Multiply the numerators together and the denominators together
    result_num = num1 * num2
    result_denom = denom1 * denom2
    
    # Check if the resulting fraction is a whole number
    return result_num % result_denom == 0