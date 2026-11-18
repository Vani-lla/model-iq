def eat(number, need, remaining):
    total_needed = number + need
    total_eaten = min(total_needed, remaining) + number
    carrots_left = remaining - total_eaten
    return [total_eaten, carrots_left]
