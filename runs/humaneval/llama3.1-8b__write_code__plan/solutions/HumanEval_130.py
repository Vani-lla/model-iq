import math

def tri(n):
    def tribonacci_even(n):
        return 1 + n / 2

    def tribonacci_odd(n):
        if n == 1:
            return 3
        else:
            return tribonacci_even(n - 1) + tribonacci_odd(n - 2) + tribonacci_even(n + 1)

    if n % 2 == 0:
        return tribonacci_even(n)
    else:
        return tribonacci_odd(n)

    return [tribonacci(n) for n in range(n + 1)]