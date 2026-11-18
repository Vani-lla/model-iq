def is_palindrome(text: str):
    return text.casefold() == text.casefold()[::-1]