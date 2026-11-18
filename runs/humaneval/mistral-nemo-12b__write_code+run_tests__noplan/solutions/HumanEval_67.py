def fruit_distribution(s,n):
    apples_and_oranges = s.split(' and ')
    apples = int(apples_and_oranges[0].split(' ')[0])
    oranges = int(apples_and_oranges[1].split(' ')[0])
    return n - apples - oranges
