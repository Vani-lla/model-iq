def solve(N):
    return bin(N).count('1')

# Test cases
print(solve(1000))
print(solve(150))
print(solve(147))