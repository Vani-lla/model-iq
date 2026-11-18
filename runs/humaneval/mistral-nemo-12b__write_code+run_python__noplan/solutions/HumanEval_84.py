def solve(N):
    binary_sum = sum(int(digit) for digit in bin(N)[2:])
    return bin(binary_sum)[2:]

assert solve(1000) == '1'
assert solve(150) == '110'
assert solve(147) == '1100'
