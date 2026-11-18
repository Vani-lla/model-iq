def file_name_check(file_name):
    # Check if the file name contains exactly one dot ('.')
    if '.' not in file_name or file_name.count('.') != 1:
        return 'No'
    # Split the file name into parts before and after the dot
    parts = file_name.split('.
')
    # Check if the part before the dot starts with a letter from the latin alphabet
    if not parts[0].startswith(('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z')):
        return 'No'
    # Check if the part after the dot is one of the allowed extensions: ['txt', 'exe', 'dll']
    if parts[1] not in ['txt', 'exe', 'dll']:
        return 'No'
    # Check if the part before the dot contains more than three digits
    if len([char for char in parts[0] if char.isdigit()]) > 3:
        return 'No'
    # If all conditions are met, return 'Yes'
    return 'Yes'