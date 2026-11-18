def greatest_common_divisor(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a

# Test cases
assert greatest_common_divisor(3, 5) == 1
assert greatest_common_divisor(25, 15) == 5
assert greatest_common_divisor(100, 200) == 100
assert greatest_common_divisor(7, 13) == 1
assert greatest_common_divisor(270, 192) == 6