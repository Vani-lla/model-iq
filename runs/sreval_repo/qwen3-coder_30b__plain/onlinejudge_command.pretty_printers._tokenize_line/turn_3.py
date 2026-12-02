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
            # Separate trailing whitespace from newline
            whitespace = newline.rstrip('\n')
            actual_newline = newline[len(whitespace):]
            if whitespace:
                tokens.append(_PrettyToken(_PrettyTokenType.WHITESPACE, whitespace))
            if actual_newline:
                tokens.append(_PrettyToken(_PrettyTokenType.NEWLINE, actual_newline))

    return tokens
