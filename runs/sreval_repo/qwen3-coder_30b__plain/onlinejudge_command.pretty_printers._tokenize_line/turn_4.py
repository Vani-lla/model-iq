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
            whitespace = newline.rstrip('\n')
            newline = newline[len(whitespace):]
            if whitespace:
                tokens.append(_PrettyToken(_PrettyTokenType.WHITESPACE, whitespace))
                tokens.append(_PrettyToken(_PrettyTokenType.HINT, '(trailing whitespace)'))
            if newline:
                tokens.append(_PrettyToken(_PrettyTokenType.NEWLINE, newline))

    return tokens
