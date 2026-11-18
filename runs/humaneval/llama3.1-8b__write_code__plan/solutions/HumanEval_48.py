def is_palindrome(text: str):
    return text.casefold() == text.casefold()[::-1]

# Test cases
print(is_palindrome(''))  # True
print(is_palindrome('aba'))  # True
print(is_palindrome('aaaaa'))  # True
print(is_palindrome('zbcd'))  # False