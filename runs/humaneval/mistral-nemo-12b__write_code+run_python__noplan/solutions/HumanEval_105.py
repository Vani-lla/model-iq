def by_length(arr):
    names = ['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine']
    result = [names[i-1] for i in sorted(arr) if 1 <= i <= 9]
    return result[::-1]

