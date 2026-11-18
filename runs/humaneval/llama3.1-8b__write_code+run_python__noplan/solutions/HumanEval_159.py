def eat(number, need, remaining):
    total_eaten = number + need
    remaining_carrots = remaining - need
    if remaining_carrots < 0:
        remaining_carrots = 0
    return [total_eaten, remaining_carrots]

print(eat(5, 6, 10))  # [11, 4]
print(eat(4, 8, 9))  # [12, 1]
print(eat(1, 10, 10))  # [11, 0]
print(eat(2, 11, 5))  # [7, 0]