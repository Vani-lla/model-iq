def is_palindrome(text: str) -> bool:
    # Normalize the text by converting it to lowercase
    text = text.lower()
    # Remove non-alphanumeric characters
    text = ''.join(char for char in text if char.isalnum())
    # Check if the text is equal to its reverse
    return text == text[::-1]