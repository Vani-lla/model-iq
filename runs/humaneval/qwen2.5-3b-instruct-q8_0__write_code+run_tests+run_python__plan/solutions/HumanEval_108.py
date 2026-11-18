def count_nums(arr):
    count = 0
    for num in arr:
        if num > 0:
            count += 1
        else:
            num_str = str(num)
            for digit in num_str:
                if digit == '-':
                    continue
                count += int(digit)
    return count