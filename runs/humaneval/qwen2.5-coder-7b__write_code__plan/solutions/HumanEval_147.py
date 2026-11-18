def get_max_triples(n):
    # Generate the array a
    a = [i * i - i + 1 for i in range(1, n + 1)]

    # Initialize the counter for valid triples
    count = 0

    # Generate all possible triples and check for multiples of 3
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    count += 1

    # Return the count of valid triples
    return count
