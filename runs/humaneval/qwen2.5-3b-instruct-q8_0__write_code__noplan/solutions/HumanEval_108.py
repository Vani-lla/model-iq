def count_nums(arr):
    count = 0
    for num in arr:
        if num > 0:
            count += 1
        elif num < 0:
            num_str = str(num)
            for digit in num_str:
                if digit != '-':
                    count += int(digit)
    return count