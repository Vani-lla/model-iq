def will_it_fly(q, w):
    return len(q) == len(q[::-1]) and sum(q) <= w