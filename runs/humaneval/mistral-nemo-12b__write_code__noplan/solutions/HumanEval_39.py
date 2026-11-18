def prime_fib(n: int):
    fib = [2, 3]
    def is_prime(num:
        int) -> bool:
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib[n - 1]



