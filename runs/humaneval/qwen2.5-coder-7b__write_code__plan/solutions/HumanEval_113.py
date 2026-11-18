def odd_count(lst):
    template = "the number of odd elements i in the strin i of the iput."
    results = []
    for s in lst:
        odd_count = sum(1 for char in s if int(char) % 2 != 0)
        result = template.replace('i', str(odd_count))
        results.append(result)
    return results
