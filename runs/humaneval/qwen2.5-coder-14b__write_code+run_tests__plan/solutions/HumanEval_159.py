def eat(number, need, remaining):
    total_needed = number + need
    if remaining >= total_needed:
        return [total_needed, remaining - total_needed]
    else:
        return [number + remaining, 0]