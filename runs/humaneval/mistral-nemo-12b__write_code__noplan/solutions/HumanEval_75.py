def is_multiply_prime(a):
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    if a < 2:
        return False
    for i in range(len(primes)-2):
        if a == primes[i] * primes[i+1] * primes[i+2]:
            return True
    return False