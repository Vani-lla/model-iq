import operator

def sort_array(arr):
    # Count the number of ones in the binary representation of each number
    def count_ones(n):
        return bin(n).count('1')

    # Sort the array based on the count of ones and decimal value
    return sorted(arr, key=operator.itemgetter(count_ones, lambda x: x))
