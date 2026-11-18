def is_palindrome(text: str):
    return text == text[::-1]

is_palindrome('')

is_palindrome('aba')

is_palindrome('aaaaa')

is_palindrome('zbcd')