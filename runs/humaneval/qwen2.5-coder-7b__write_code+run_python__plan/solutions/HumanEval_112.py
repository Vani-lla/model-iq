def reverse_delete(s, c):
    # Step 2: Create a new string by removing all characters from s that are present in c
    result = ''.join(char for char in s if char not in c)

    # Step 3: Check if the resulting string is a palindrome
    is_palindrome = result == result[::-1]

    # Step 4: Return a tuple containing the resulting string and a boolean indicating whether it is a palindrome
    return (result, is_palindrome)