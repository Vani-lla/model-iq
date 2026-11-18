def file_name_check(file_name):
    if file_name.count(".") != 1:
        return 'No'
    if not file_name[:file_name.index(".")].isalpha() or file_name.count(".") > 1:
        return 'No'
    if file_name[file_name.index(".") + 1:].count(".") > 0:
        return 'No'
    if file_name[file_name.index(".") + 1:] not in ['txt', 'exe', 'dll']:
        return 'No'
    if file_name.count("0") > 3 or file_name.count("1") > 3 or file_name.count("2") > 3 or file_name.count("3") > 3 or file_name.count("4") > 3 or file_name.count("5") > 3 or file_name.count("6") > 3 or file_name.count("7") > 3 or file_name.count("8") > 3 or file_name.count("9") > 3:
        return 'No'
    return 'Yes'