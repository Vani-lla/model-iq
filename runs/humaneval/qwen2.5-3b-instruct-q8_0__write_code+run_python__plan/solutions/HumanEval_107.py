def even_odd_palindrome(n):
    # Plan:
    # 1. Check if n is within the range 1 to 10^3
    # 2. Initialize counters for even and odd palindromes
    # 3. Iterate through numbers from 1 to n
    # 4. For each number, check if it is a palindrome
    # 5. If it is a palindrome, increment the appropriate counter
    # 6. Return the counters as a tuple
    if not 1 <= n <= 10**3:
        return None
    even_count, odd_count = 0, 0
    for num in range(1, n + 1):
        if str(num) == str(num)[::-1]:
            if num % 2 == 0:
                even_count += 1
            else:
                odd_count += 1
    return (even_count, odd_count)