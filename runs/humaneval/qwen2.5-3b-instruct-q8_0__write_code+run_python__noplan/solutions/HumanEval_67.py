def fruit_distribution(s, n):
    return n - (int(s.split('apples')[0].split(' ')[0]) + int(s.split('oranges')[0].split(' ')[0]))