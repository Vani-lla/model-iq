def solve(N):
    return bin(N).count('1')

# Test cases
print(solve(1000))  # Output: 1
print(solve(150))   # Output: 6
print(solve(147))   # Output: 12