def _tokenize_line(line: str) -> List[_PrettyToken]:
    tokens = []
    l = 0
    while l < len(line):
        r = l + 1
        while r < len(line) and (line[l] in ' \t') == (line[r] in ' \t'):
            r += 1
        if line[l] in ' \t':
            typ = _PrettyTokenType.WHITESPACE
        elif line[l] == '\n':
            typ = _PrettyTokenType.NEWLINE
        else:
            typ = _PrettyTokenType.BODY
        tokens.append(_PrettyToken(typ, line[l:r]))
        l = r
    return tokens
