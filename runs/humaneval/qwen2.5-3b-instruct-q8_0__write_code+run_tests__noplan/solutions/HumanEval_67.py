def fruit_distribution(s, n):
    fruits = s.split('apples')[0].split(' ')[0]
    fruits += s.split('oranges')[0].split(' ')[0]
    return n - int(fruits)