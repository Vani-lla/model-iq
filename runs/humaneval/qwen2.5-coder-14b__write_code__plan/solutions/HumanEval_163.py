def generate_integers(a, b):
    # Ensure a and b are positive integers
    if a <= 0 or b <= 0:
        raise ValueError("Both a and b must be positive integers.")
    
    # Determine the range between a and b, inclusive
    start = min(a, b)
    end = max(a, b)
    
    # Filter out the even numbers within this range
    even_numbers = [num for num in range(start, end + 1) if num % 2 == 0]
    
    # Return the filtered list of even numbers in ascending order
    return even_numbers