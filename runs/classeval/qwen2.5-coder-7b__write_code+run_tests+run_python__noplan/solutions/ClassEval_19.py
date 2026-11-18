class ChandrasekharSieve:
    def __init__(self, n):
        self.n = n
        self.primes = self.generate_primes()

    def generate_primes(self):
        sieve = [True] * (self.n + 1)
        sieve[0] = sieve[1] = False
        for start in range(2, int(self.n**0.5) + 1):
            if sieve[start]:
                for multiple in range(start*start, self.n + 1, start):
                    sieve[multiple] = False
        return [num for num, is_prime in enumerate(sieve) if is_prime]

    def get_primes(self):
        return self.primes
