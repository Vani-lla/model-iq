def fibfib(n: int) -> int:
    memo = {0: 0, 1: 0, 2: 1}

    def fibfib_helper(n: int) -> int:
        if n in memo:
            return memo[n]
        memo[n] = fibfib_helper(n-1) + fibfib_helper(n-2) + fibfib_helper(n-3)
        return memo[n]

    return fibfib_helper(n)

# Test function
def test_fibfib():
    assert fibfib(1) == 0
    assert fibfib(5) == 4
    assert fibfib(8) == 24

# Run tests
test_fibfib()