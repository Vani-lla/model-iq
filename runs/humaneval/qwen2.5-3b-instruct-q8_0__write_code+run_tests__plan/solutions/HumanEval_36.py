def is_divisible_by_11_or_13(num: int) -> bool:
    return num % 11 == 0 or num % 13 == 0

def count_digit_seven(num: int) -> int:
    count = 0
    while num > 0:
        if num % 10 == 7:
            count += 1
        num //= 10
    return count

def fizz_buzz(n: int) -> int:
    count = 0
    for i in range(1, n):
        if is_divisible_by_11_or_13(i):
            count += count_digit_seven(i)
    return count