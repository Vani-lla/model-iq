def is_nested(string):
    def is_nested_subsequence(subseq):
        stack = []
        for char in subseq:
            if char == '[':
                stack.append(char)
            elif char == ']' and stack:
                stack.pop()
            else:
                return False
        return len(stack) == 1

    for i in range(len(string) - 1):
        for j in range(i + 2, len(string) + 1):
            subseq = string[i:j]
            if is_nested_subsequence(subseq):
                return True
    return False