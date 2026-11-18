def fruit_distribution(s,n):
    # Split the input string to separate the count of apples and oranges from the basket description.
    count_apples, count_oranges = s.split()[0].split(' apples and ')[1].split(' oranges')
    # Convert the counts of apples and oranges into integers.
    count_apples, count_oranges = int(count_apples), int(count_oranges)
    # Subtract the sum of apples and oranges from the total number of fruits to find the number of mangoes.
    count_mangoes = n - count_apples - count_oranges
    return count_mangoes