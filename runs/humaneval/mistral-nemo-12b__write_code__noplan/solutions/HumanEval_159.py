def eat(number: int, need: int, remaining: int) -> list:
    eaten = number + need
    if remaining >= need:
        left = remaining - need
    else:
        eaten = remaining + number
        left = 0
    return [eaten, left]
