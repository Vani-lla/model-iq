def words_string(s):
    # Split the string by commas and spaces
    words = s.split(', ') + s.split(',').split(' ')
    # Remove any empty strings that may result from consecutive delimiters
    words = [word for word in words if word]
    return words