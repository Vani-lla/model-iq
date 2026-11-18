
def fruit_distribution(s, n):
    # Split the string to separate apples and oranges
    parts = s.split()
    # Extract the number of apples and oranges
    num_apples = int(parts[0].split(' ')[0])
    num_oranges = int(parts[1].split(' ')[0])
    # Calculate the number of mangoes
    num_mangoes = n - num_apples - num_oranges
    return num_mangoes
