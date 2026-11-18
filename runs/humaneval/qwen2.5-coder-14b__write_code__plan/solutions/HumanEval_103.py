def rounded_avg(n, m):
    if n > m:
        return -1
    total_sum = sum(range(n, m + 1))
    count = m - n + 1
    average = total_sum / count
    rounded_avg = round(average)
    binary_representation = bin(rounded_avg)
    return binary_representation