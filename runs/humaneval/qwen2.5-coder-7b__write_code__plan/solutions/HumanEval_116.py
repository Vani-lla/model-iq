def sort_array(arr):
    if not arr:
        return []

    sorted_arr = []
    count_tuples = []

    for num in arr:
        binary_representation = bin(num)[2:]  # Get binary representation without '0b'
        count_ones = binary_representation.count('1')
        count_tuples.append((count_ones, num))

    count_tuples.sort(key=lambda x: (x[0], x[1]))

    for count_tuple in count_tuples:
        sorted_arr.append(count_tuple[1])

    return sorted_arr
