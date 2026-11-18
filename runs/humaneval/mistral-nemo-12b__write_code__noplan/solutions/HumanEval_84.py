def solve(N):
    binary_sum = sum(int(digit) for digit in bin(N)[2:])
    return bin(binary_sum)[2:]

solve(1000)
solve(150)
solve(147)