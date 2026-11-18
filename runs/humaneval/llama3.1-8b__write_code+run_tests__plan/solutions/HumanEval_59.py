def largest_prime_factor(n: int):
    def is_prime(num: int):
        if num < 2:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True

    factors = [i for i in range(2, n + 1) if n % i == 0]
    prime_factors = [factor for factor in factors if is_prime(factor)]
    return max(prime_factors) if prime_factors else None