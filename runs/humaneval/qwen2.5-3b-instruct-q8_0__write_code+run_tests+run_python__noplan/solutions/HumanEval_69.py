def search(lst):
    count = {}
    for num in lst:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1
    result = -1
    for num in sorted(count.keys()):
        if count[num] >= num and num > result:
            result = num
    return result