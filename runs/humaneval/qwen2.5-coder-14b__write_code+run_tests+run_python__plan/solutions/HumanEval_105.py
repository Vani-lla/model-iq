def by_length(arr):
    names = ['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine']
    filtered = [x for x in arr if 1 <= x <= 9]
    sorted_filtered = sorted(filtered)
    reversed_sorted = sorted_filtered[::-1]
    named = [names[x-1] for x in reversed_sorted]
    return named