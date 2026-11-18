class ChandrasekharSieve:
    def __init__(self, n):
        self.n = n
        self.primes = self.generate_primes()

    def generate_primes(self):
        primes = [True for _ in range(self.n+1)]
        p = 2
        while (p * p <= self.n):
            if (primes[p] == True):
                for i in range(p * p, self.n+1, p):
                    primes[i] = False
            p += 1
        prime_numbers = [p for p in range(2, self.n) if primes[p]]
        return prime_numbers

    def get_primes(self):
        return self.primes
