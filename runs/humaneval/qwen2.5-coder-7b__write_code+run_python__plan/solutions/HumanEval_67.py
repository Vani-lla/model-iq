def fruit_distribution(s, n):
    # Extract the number of apples and oranges from the input string
    parts = s.split()
    apples = int(parts[0])
    oranges = int(parts[3])

    # Subtract the sum of apples and oranges from the total number of fruits to get the number of mangoes
    mangoes = n - apples - oranges

    # Return the number of mangoes
    return mangoes
