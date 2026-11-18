def fruit_distribution(s, n):
    s = s.replace('apples', '1').replace('oranges', '1')
    return n - sum(map(int, s.split()))