import operator

def count_ones(n):
    return bin(n).count('1')

def sort_array(arr):
    return sorted(arr, key=operator.itemgetter(1), reverse=True)

# Test the function
arr = [1, 5, 2, 3, 4]
print(sort_array(arr))