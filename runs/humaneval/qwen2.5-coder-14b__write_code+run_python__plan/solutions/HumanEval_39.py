def prime_fib(n: int):
    def is_prime(num):
        if num <= 1:
            return False
        if num <= 3:
            return True
        if num % 2 == 0 or num % 3 == 0:
            return False
        i = 5
        while i * i <= num:
            if num % i == 0 or num % (i + 2) == 0:
                return False
            i += 6
        return True

    fib1, fib2 = 0, 1
    prime_fibs = []
    while len(prime_fibs) < n:
        fib1, fib2 = fib2, fib1 + fib2
        if is_prime(fib2):
            prime_fibs.append(fib2)
    return prime_fibs[-1]