def make_a_pile(n):
    stones = []
    for i in range(n):
        if n % 2 == 1:
            stones.append(i * 2 + 1)
        else:
            stones.append(i * 2 + 2)
    return stones
