def fruit_distribution(s,n):
    # Split the input string
    apples_oranges, total_fruits = s.split(' and ')[0], int(s.split(' and ')[1].split(' ')[0])

    # Extract the numbers
    apples, oranges = int(apples_oranges.split(' ')[0]), int(apples_oranges.split(' ')[1].split(' ')[0])

    # Calculate the total number of apples and oranges
    total_apples_oranges = apples + oranges

    # Subtract the total number of apples and oranges from the total number of fruits
    mangoes = total_fruits - total_apples_oranges

    return mangoes