def is_palindrome(text: str) -> bool:
    # Normalize the text by converting it to lowercase
    normalized_text = text.lower()
    
    # Remove non-alphanumeric characters
    filtered_text = ''.join(char for char in normalized_text if char.isalnum())
    
    # Check if the filtered text is equal to its reverse
    return filtered_text == filtered_text[::-1]