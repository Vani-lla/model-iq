def eat(number, need, remaining):
    if remaining >= need:
        total_eaten = number + need
        remaining -= need
    else:
        total_eaten = number + remaining
        remaining = 0
    return [total_eaten, remaining]