def below_threshold(l: list, t: int):
    return all(i < t for i in l)

write_code_tool(below_threshold([1, 2, 4, 10], 100))