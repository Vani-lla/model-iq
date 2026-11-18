def file_name_check(file_name):
    count_digits = sum(c.isdigit() for c in file_name)
    if count_digits > 3 or '.' not in file_name or not file_name[:file_name.find('.')] or not file_name[:file_name.find('.')]\.a-zA-Z or file_name[file_name.find('.')+1:] not in ['txt', 'exe', 'dll']:
        return 'No'
    return 'Yes'