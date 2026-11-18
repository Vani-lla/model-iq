def add_elements(arr, k):
    # Filter elements with at most two digits from the first k elements
    filtered_elements = [x for x in arr[:k] if -99 <= x <= 99]

    # Sum up the filtered elements
    return sum(filtered_elements)

# Test cases
test_cases = [
    ([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4, 24),
    ([10, 20, 30, 40, 50], 5, 150),
    ([1, 2, 3, 4, 5], 3, 6),
    ([100, 200, 300], 2, 0),
    ([10, 20, 30, 40, 50], 1, 10),
    ([1, 2, 3, 4, 5], 10, 15)
]

# Run test cases
def run_tests(test_cases):
    for i, (arr, k, expected) in enumerate(test_cases):
        result = add_elements(arr, k)
        assert result == expected, f"Test case {i+1} failed: expected {expected}, got {result}"
        print(f"Test case {i+1} passed")

run_tests(test_cases)
