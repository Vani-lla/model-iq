def make_a_pile(n):
    pile = [n]
    i = n
    while len(pile) < n:
        if i % 2 == 0:
            pile.append(i + 2)
        else:
            pile.append(i + 1)
        i += 1
    return pile