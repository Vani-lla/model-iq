def make_a_pile(n):
    if n % 2 == 0:
        start = n
    else:
        start = n + 1
    pile = [start]
    for i in range(1, n):
        if start % 2 == 0:
            start += 2
        else:
            start += 2
        pile.append(start)
    return pile
