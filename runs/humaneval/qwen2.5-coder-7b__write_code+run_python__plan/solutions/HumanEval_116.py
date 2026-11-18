def count_ones(n):
    return bin(n).count('1')

def sort_array(arr):
    return sorted(arr, key=lambda x: (count_ones(x), x))
