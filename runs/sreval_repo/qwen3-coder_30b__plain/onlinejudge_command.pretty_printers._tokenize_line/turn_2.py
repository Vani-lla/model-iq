def _tokenize_line(line: str) -> List[_PrettyToken]:
    # Separate the content from trailing whitespace/newlines
    body = line.rstrip()
    newline = line[len(body):]
    
    tokens = []

    # add the body of line
    if body:
        tokens += _tokenize_str(body)

    # add newlines (if any)
    if newline:
        tokens.append(_PrettyToken(_PrettyTokenType.NEWLINE, newline))

    return tokens
