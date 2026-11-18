def by_length(arr):
    result = []
    for num in sorted(arr):
        if 1 <= num <= 9:
            result.append(str(num))
    result = result[::-1]
    digit_names = {'1': 'One', '2': 'Two', '3': 'Three', '4': 'Four', '5': 'Five', '6': 'Six', '7': 'Seven', '8': 'Eight', '9': 'Nine'}
    return [digit_names[num] for num in result]