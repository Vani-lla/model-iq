from typing import List


def is_prime(num: int) -> bool:
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def factorize(n: int) -> List[int]:
    factors = []
    divisor = 2
    while n > 1:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    return factors

# Test cases
def test_factorize():
    assert factorize(8) == [2, 2, 2], 'Test case 1 failed'
    assert factorize(25) == [5, 5], 'Test case 2 failed'
    assert factorize(70) == [2, 5, 7], 'Test case 3 failed'

# Run tests
test_factorize()
