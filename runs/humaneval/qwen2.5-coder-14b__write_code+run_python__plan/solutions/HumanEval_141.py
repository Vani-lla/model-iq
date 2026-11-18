def file_name_check(file_name):
    parts = file_name.split('.')
    if len(parts) != 2:
        return 'No'
    name_part, extension_part = parts
    if not name_part or not name_part[0].isalpha():
        return 'No'
    if extension_part not in ['txt', 'exe', 'dll']:
        return 'No'
    if sum(c.isdigit() for c in file_name) > 3:
        return 'No'
    return 'Yes'