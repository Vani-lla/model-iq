def _parse_pre_yarn_history_records(lines):
    """Parse a sequence of text lines and yield a dictionary for each
    detected record."""
    for line_num, line in enumerate(lines):
        # skip empty lines
        if not line.strip():
            continue

        match = _PRE_YARN_HISTORY_RECORD.match(line)
        if not match:
            continue

        record = dict(
            type=match.group('type'),
            fields={},
            start_line=line_num,
            num_lines=1,
        )

        # parse key-value pairs
        for key_match in _PRE_YARN_HISTORY_KEY_PAIR.finditer(match.group('key_pairs') or ''):
            key = key_match.group('key')
            value = key_match.group('escaped_value')

            # unescape the value
            value = _pre_yarn_history_unescape(value)

            record['fields'][key] = value

        yield record
