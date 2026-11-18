def file_name_check(file_name):
    
    # Check if the file name is valid
    
    # Check if there are more than three digits in the file name
    if sum(c.isdigit() for c in file_name) > 3:
        return 'No'
    
    # Check if the file name contains exactly one dot
    if file_name.count('.') != 1:
        return 'No'
    
    # Check if the substring before the dot is empty or starts with a non-alphabetic character
    if not file_name[0].isalpha():
        return 'No'
    
    # Check if the substring after the dot is one of ['txt', 'exe', 'dll']
    if file_name.split('.')[-1] not in ['txt', 'exe', 'dll']:
        return 'No'
    
    # If all checks pass, the file name is valid
    return 'Yes'
