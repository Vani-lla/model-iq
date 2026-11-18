import re
def is_palindrome(text: str) -> bool:
    # Normalize the text by converting it to lowercase
    text = text.lower()
    # Remove non-alphanumeric characters
    text = re.sub(r'[^a-z0-9]', '', text)
    # Check if the text is equal to its reverse
    return text == text[::-1]