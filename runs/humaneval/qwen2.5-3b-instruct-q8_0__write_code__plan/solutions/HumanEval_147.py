def get_max_triples(n):
    # Initialize an array a of length n where each element a[i] = i * i - i + 1
    a = [i * i - i + 1 for i in range(1, n + 1)]

    # Initialize a counter count to zero
    count = 0

    # Iterate through all possible triples (i, j, k) such that 1 ≤ i < j < k ≤ n
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                # Check if a[i] + a[j] + a[k] is a multiple of 3
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    count += 1

    # Return the counter count
    return count