def is_palindrome(string: str) -> bool:
    if not string:
        return ''
    for i in range(len(string), -1, -1):
        if is_palindrome(string[i:]):
            return string + string[:i][::-1]