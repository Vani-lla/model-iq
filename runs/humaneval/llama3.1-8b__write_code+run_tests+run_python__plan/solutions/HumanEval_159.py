def eat(number, need, remaining):
    total_needed = number + need
    total_eaten = min(total_needed, remaining) + number
    carrots_left = remaining - total_eaten
    return [total_eaten, carrots_left]

# Test cases
print(eat(5, 6, 10))  # -> [11, 4]
print(eat(4, 8, 9))  # -> [12, 1]
print(eat(1, 10, 10))  # -> [11, 0]
print(eat(2, 11, 5))  # -> [7, 0]