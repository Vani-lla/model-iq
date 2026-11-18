def eat(number, need, remaining):
    return [number + need, remaining - need if remaining >= need else remaining]
