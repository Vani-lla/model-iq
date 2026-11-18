def fib(n: int):
    if n <= 1:
        return n
    else:
        return fib(n-1) + fib(n-2)
def main():
    print(fib(10))
    print(fib(1))
    print(fib(8))