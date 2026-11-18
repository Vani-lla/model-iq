def fib(n: int):
    if n <= 2:
        return n
    else:
        return fib(n-1) + fib(n-2)

# Test cases
print(fib(10))
print(fib(1))
print(fib(8))