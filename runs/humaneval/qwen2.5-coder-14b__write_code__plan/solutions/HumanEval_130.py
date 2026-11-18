def tri(n):
    # Base case
    if n == 1:
        return [1, 3]
    
    # Initialize the sequence with the base case
    sequence = [1, 3]
    
    # Calculate the sequence up to tri(n)
    for i in range(2, n + 1):
        if i % 2 == 0:
            sequence.append(1 + i / 2)
        else:
            # For odd i, we need to calculate tri(i + 1) first
            if i + 1 > n:
                sequence.append(sequence[i - 1] + sequence[i - 2] + 3)
            else:
                sequence.append(sequence[i - 1] + sequence[i - 2] + sequence[i + 1])
    
    return sequence