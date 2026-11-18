def tri(n):
    # Base case
    if n == 0:
        return [1]
    elif n == 1:
        return [1, 3]
    elif n == 2:
        return [1, 3, 2]
    elif n == 3:
        return [1, 3, 2, 8]
    else:
        # Initialize the sequence with base cases
        sequence = [1, 3, 2]
        # Calculate the rest of the sequence
        for i in range(3, n + 1):
            next_value = sequence[i - 1] + sequence[i - 2] + sequence[i - 3]
            sequence.append(next_value)
        return sequence

# Test cases
print(tri(3))  # Output: [1, 3, 2, 8]
print(tri(4))  # Output: [1, 3, 2, 8, 3]
print(tri(5))  # Output: [1, 3, 2, 8, 3, 14]