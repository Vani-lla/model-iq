def hex_key(num):
    prime_hex = '2357BDF'
    count = 0
    for digit in num:
        if digit in prime_hex:
            count += 1
    return count