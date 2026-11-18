def make_a_pile(n):
    stones = [n]
    current_stones = n
    for _ in range(1, n):
        if current_stones % 2 == 0:
            current_stones += 2
        else:
            current_stones += 2
        stones.append(current_stones)
    return stones