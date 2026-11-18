def hex_key(num):
    prime_hex = {'2': True, '3': True, '5': True, '7': True, 'B': True, 'D': True}
    count = 0
    for digit in num:
        if digit in prime_hex:
            count += 1
    return count