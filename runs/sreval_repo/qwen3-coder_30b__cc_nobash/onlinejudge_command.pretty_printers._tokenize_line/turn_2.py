def _tokenize_line(line: str) -> List[_PrettyToken]:
    body = line.rstrip()
    newline = line[len(body):]
    tokens = []

    # add the body of line
    if body:
        tokens += _tokenize_str(body)

    # add newlines
    if newline:
        if newline in ('\n', '\r\n'):
            tokens.append(_PrettyToken(_PrettyTokenType.NEWLINE, newline))
        else:
            # For any other trailing characters, just add them as newline tokens
            tokens.append(_PrettyToken(_PrettyTokenType.NEWLINE, newline))

    return tokens
