def solve(N):
    return bin(N).replace("0b", "").count("1")