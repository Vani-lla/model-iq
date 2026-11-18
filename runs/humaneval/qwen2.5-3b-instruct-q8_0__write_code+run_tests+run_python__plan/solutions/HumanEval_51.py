def remove_vowels(text):
    result = ''
    vowels = 'aeiouAEIOU'
    for char in text:
        if char not in vowels:
            result += char
    return result