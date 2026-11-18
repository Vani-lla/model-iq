def how_many_times(string: str, substring: str) -> int:
    if not substring:
        return 0
    count = 0
    i = 0
    while i < len(string):
        i = string.find(substring, i)
        if i != -1:
            count += 1
            i += 1
        else:
            break
    return count