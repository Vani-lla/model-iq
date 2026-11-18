import re

def fruit_distribution(s,n):
    # Split the input string
    apples_oranges, total_fruits = s.split(" ")
    # Extract the numbers
    apples_oranges = re.findall("\d+", apples_oranges)
    # Calculate the total number of apples and oranges
    total_apples_oranges = int(apples_oranges[0]) + int(apples_oranges[1].replace("apples and ", "").replace("oranges", ""))
    # Calculate the number of mangoes
    return int(total_fruits) - total_apples_oranges