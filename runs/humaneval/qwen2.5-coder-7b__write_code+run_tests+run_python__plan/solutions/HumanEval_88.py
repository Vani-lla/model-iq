def sort_array(array):
    if len(array) <= 1:
        return array.copy()

    first_element = array[0]
    last_element = array[-1]
    sum_of_elements = first_element + last_element

    if sum_of_elements % 2 == 0:
        sorted_array = sorted(array, reverse=True)
    else:
        sorted_array = sorted(array)

    return sorted_array.copy()