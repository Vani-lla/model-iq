def _parse_mode(line: str) -> Optional[Mode]:
    result = re.match(_mode_pattern, line)
    if not result:
        return None

    matches = result.groupdict()

    mode: Mode = {
        "resolution_width": int(matches["resolution_width"]),
        "resolution_height": int(matches["resolution_height"]),
        "is_high_resolution": matches["is_high_resolution"] is not None,
        "frequencies": []
    }

    # Parse frequencies from the rest of the line
    # Split by whitespace and process each token
    tokens = matches["rest"].split()
    for token in tokens:
        # Skip empty tokens and star markers
        if not token or token == '*':
            continue

        try:
            frequency: Frequency = {
                "frequency": float(token.rstrip('*+')),
                "is_current": '*' in token,
                "is_preferred": '+' in token or '*' in token
            }
            mode["frequencies"].append(frequency)
        except ValueError:
            # Skip tokens that can't be converted to float
            continue

    return mode
