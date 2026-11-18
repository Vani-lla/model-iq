def tri(n):
    if n == 0:
        return [1]
    elif n == 1:
        return [1, 3]
    
    # Initialize the list with the first two known values
    tribonacci = [1, 3]
    
    # Calculate the Tribonacci sequence up to tri(n)
    for i in range(2, n + 1):
        if i % 2 == 0:
            tribonacci.append(1 + i / 2)
        else:
            # For odd i, we need to calculate tri(i + 1) first
            if i + 1 > n:
                tribonacci.append(1 + (i + 1) / 2)
            tribonacci.append(tribonacci[i - 1] + tribonacci[i - 2] + tribonacci[i + 1])
    
    return tribonacci

# Test the function
print(tri(3))  # Output: [1, 3, 2, 8]