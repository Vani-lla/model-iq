def is_palindrome(string: str) -> bool:
    return string == string[::-1]


def make_palindrome(string: str) -> str:
    # Implement the is_palindrome function
    def is_palindrome(string: str) -> bool:
        return string == string[::-1]

    # Implement the make_palindrome function
    def make_palindrome(string: str) -> str:
        # Find the longest postfix of the supplied string that is a palindrome
        postfix = string
        while not is_palindrome(postfix):
            postfix = postfix[1:]
        # Append to the end of the string the reverse of the string prefix that comes before the palindromic suffix
        prefix = string[:len(string) - len(postfix)]
        return postfix + prefix[::-1]