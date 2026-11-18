def fib(n: int) -> int:
    if n < 0:
        raise ValueError('Input must be a non-negative integer')
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n-1) + fib(n-2)

# Test cases
def test_fib():
    assert fib(10) == 55
    assert fib(1) == 1
    assert fib(8) == 21

# Run tests
test_fib()