def is_palindrome(text: str):
    if not text:
        return True
    cleaned_text = ''.join(char.lower() for char in text if char.isalnum())
    return cleaned_text == cleaned_text[::-1]