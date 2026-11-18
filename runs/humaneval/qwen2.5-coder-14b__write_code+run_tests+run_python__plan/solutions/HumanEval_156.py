def int_to_mini_roman(number):
    # Define a mapping of integer values to their corresponding Roman numeral symbols
    roman_map = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    
    # Initialize an empty string to build the Roman numeral representation
    result = ''
    
    # Iterate over the mapping from largest to smallest value
    for value, symbol in roman_map:
        # For each value, determine how many times it fits into the remaining number
        while number >= value:
            # Append the corresponding Roman numeral symbol to the result string
            result += symbol
            # Subtract the value from the remaining number
            number -= value
    
    # Return the result string in lowercase
    return result.lower()