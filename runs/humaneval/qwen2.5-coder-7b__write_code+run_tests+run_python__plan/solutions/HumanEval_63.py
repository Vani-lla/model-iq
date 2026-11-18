def fibfib(n: int, memo={0: 0, 1: 0, 2: 1}):
    if n in memo:
        return memo[n]
    memo[n] = fibfib(n-1, memo) + fibfib(n-2, memo) + fibfib(n-3, memo)
    return memo[n]

# Test cases
def test_fibfib():
    assert fibfib(1) == 0
    assert fibfib(5) == 4
    assert fibfib(8) == 24

# Run tests
test_fibfib()
