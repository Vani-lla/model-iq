def intersection(interval1, interval2):
    # Calculate the intersection of the two intervals
    start = max(interval1[0], interval2[0])
    end = min(interval1[1], interval2[1])

    # Check if the intervals intersect
    if start > end:
        return "NO"

    # Calculate the length of the intersection
    length = end - start

    # Check if the length is a prime number
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    # Return "YES" if the length is prime, "NO" otherwise
    return "YES" if is_prime(length) else "NO"