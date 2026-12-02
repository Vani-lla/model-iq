def _parse_pre_yarn_history_records(lines):
    """Parse a sequence of text lines and yield a dictionary for each
    detected record."""
    # Process lines to find records
    for i, line in enumerate(lines):
        if not line.strip():
            continue

        # Try to match this line as the start of a record
        match = _PRE_YARN_HISTORY_RECORD.match(line)
        if match:
            record_type = match.group('type')
            fields = {}

            # Extract key-value pairs from the match
            if match.group('key_pairs'):
                for key_match in _PRE_YARN_HISTORY_KEY_PAIR.finditer(match.group('key_pairs')):
                    key = key_match.group('key')
                    value = key_match.group('escaped_value')
                    # Unescape the value
                    fields[key] = _pre_yarn_history_unescape(value)

            yield dict(
                type=record_type,
                fields=fields,
                start_line=i,
                num_lines=1
            )
