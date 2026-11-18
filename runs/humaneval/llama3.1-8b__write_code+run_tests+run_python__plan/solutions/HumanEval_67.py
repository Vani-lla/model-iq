def fruit_distribution(s,n):
    import re
    # Split the input string
    apples_oranges, total_fruits = s.split(' and ') 
    # Extract the numbers
    apples, oranges = map(int, re.findall('\d+', apples_oranges))
    # Calculate the total number of apples and oranges
    total_apples_oranges = apples + oranges
    # Calculate the number of mangoes
    return total_fruits - total_apples_oranges