def fruit_distribution(s,n):
    apples_and_oranges = s.split(' and ')
    apples = int(apples_and_oranges[0].split(' ')[0])
    oranges = int(apples_and_oranges[1].split(' ')[0])
    return n - apples - oranges

fruit_distribution('5 apples and 6 oranges', 19)
fruit_distribution('0 apples and 1 oranges',3)
fruit_distribution('2 apples and 3 oranges', 100)
fruit_distribution('100 apples and 1 oranges',120)