def is_palindrome(text: str):
    return text.casefold() == text.casefold()[::-1]

# Test cases
print(is_palindrome(''))
print(is_palindrome('aba'))
print(is_palindrome('aaaaa'))
print(is_palindrome('zbcd'))