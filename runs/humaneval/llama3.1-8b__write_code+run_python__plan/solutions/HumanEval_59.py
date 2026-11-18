def largest_prime_factor(n: int):
    def is_prime(num: int):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    def get_factors(num: int):
        factors = []
        for i in range(2, num + 1):
            if num % i == 0:
                factors.append(i)
        return factors

    factors = get_factors(n)
    for factor in sorted(factors, reverse=True):
        if is_prime(factor):
            return factor
