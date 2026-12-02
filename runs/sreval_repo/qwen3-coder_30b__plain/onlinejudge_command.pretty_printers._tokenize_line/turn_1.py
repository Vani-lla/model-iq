def _tokenize_line(line: str) -> List[_PrettyToken]:
    tokens = []
    
    # Handle empty line
    if not line:
        return [._PrettyToken(_PrettyTokenType.BODY, '')]
    
    # Tokenize by whitespace groups
    l = 0
    while l < len(line):
        # Skip leading whitespace
        while l < len(line) and line[l] in ' \t':
            r = l + 1
            while r < len(line) and line[r] in ' \t':
                r += 1
            tokens.append(_PrettyToken(_PrettyTokenType.WHITESPACE, line[l:r]))
            l = r
        
        # Handle non-whitespace characters
        if l < len(line):
            r = l + 1
            while r < len(line) and line[r] not in ' \t':
                r += 1
            tokens.append(_PrettyToken(_PrettyTokenType.BODY, line[l:r]))
            l = r
    
    return tokens
