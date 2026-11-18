def get_max_triples(n):
    # Step 1: Generate the array a
    a = [i * i - i + 1 for i in range(1, n + 1)]

    # Step 2: Count valid triples
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    count += 1
    return count

# Test cases
def test_get_max_triples():
    assert get_max_triples(5) == 1
    assert get_max_triples(6) == 4
    assert get_max_triples(7) == 10

# Run tests
test_get_max_triples()