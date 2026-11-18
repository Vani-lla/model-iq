def file_name_check(file_name):
    # Check if the file name contains exactly one dot ('.')
    if '.' not in file_name:
        return 'No'
    # If the file name contains a dot, split the file name into two parts: before the dot and after the dot
    parts = file_name.split('.
')
    # Check if the part before the dot starts with a letter from the latin alphabet
    if not parts[0].startswith(('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z')):
        return 'No'
    # Check if the part after the dot is one of the allowed file extensions: ['txt', 'exe', 'dll']
    if parts[1] not in ['txt', 'exe', 'dll']:
        return 'No'
    # Check if the part before the dot is not empty
    if not parts[0]:
        return 'No'
    # Count the number of digits in the part before the dot
    digits_count = sum(c.isdigit() for c in parts[0])
    # Check if the number of digits is not more than three
    if digits_count > 3:
        return 'No'
    # If all conditions are met, return 'Yes'
    return 'Yes'