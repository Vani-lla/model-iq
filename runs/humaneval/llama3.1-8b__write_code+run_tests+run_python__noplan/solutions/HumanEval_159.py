def eat(number, need, remaining):
    return [number + need, remaining - need + 1 if remaining >= need else remaining]
