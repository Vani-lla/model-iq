import re

def reverse_delete(s,c):
    # Create a function to filter out characters in s that are equal to any character in c
    filtered_s = ''.join([char for char in s if char not in c])

    # Implement a function to check if a string is a palindrome
    def is_palindrome(s):
        return s == s[::-1]

    # Combine the two functions into a single function
    result = (filtered_s, is_palindrome(filtered_s))

    return result

# Test the function
print(reverse_delete('abcdedcba', 'ab'))