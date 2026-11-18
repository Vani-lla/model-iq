def int_to_mini_roman(number):
    # Define the mapping of integer values to Roman numeral symbols
    roman_map = [
        (1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'),
        (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'),
        (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')
    ]
    
    # Initialize the result string
    result = ''
    
    # Iterate over the mapping in descending order
    for value, symbol in roman_map:
        # Determine how many times the value can fit into the remaining number
        count = number // value
        # Append the corresponding Roman numeral symbol to the result string
        result += symbol * count
        # Subtract the total value added to the result string from the remaining number
        number -= value * count
    
    # Return the result string in lowercase
    return result