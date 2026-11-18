from typing import List


def factorize(n: int) -> List[int]:
    factors = []
    # Check for number of 2s that divide n
    while n % 2 == 0:
        factors.append(2)
        n = n // 2

    # n must be odd at this point, so a skip of 2 (i.e., i = i + 2) can be used
    for i in range(3, int(n**0.5) + 1, 2):
        # While i divides n, append i and divide n
        while n % i == 0:
            factors.append(i)
            n = n // i

    # This condition is to check if n is a prime number greater than 2
    if n > 2:
        factors.append(n)

    return factors

# Test cases
def test_factorize():
    assert factorize(8) == [2, 2, 2], 'Test case 1 failed'
    assert factorize(25) == [5, 5], 'Test case 2 failed'
    assert factorize(70) == [2, 5, 7], 'Test case 3 failed'
    assert factorize(1) == [], 'Test case 4 failed'
    assert factorize(2) == [2], 'Test case 5 failed'
    print('All test cases passed')

test_factorize()