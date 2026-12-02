def _parse_pre_yarn_history_records(lines):
    def yield_record_strings(lines):
        record_lines = []
        start_line = 0

        for line_num, line in enumerate(lines):
            record_lines.append(line)
            if line.endswith(' .\n'):
                yield start_line, len(record_lines), ''.join(record_lines)
                record_lines = []
                start_line = line_num + 1

    for start_line, num_lines, record_str in yield_record_strings(lines):
        # Try to parse the record using the regex
        match = _PRE_YARN_HISTORY_RECORD.match(record_str)
        if not match:
            continue
            
        record_type = match.group('type')
        if not isinstance(record_type, string_types):
            continue
            
        fields = {}
        # Parse key-value pairs from the record
        for key_match in _PRE_YARN_HISTORY_KEY_PAIR.finditer(match.group('key_pairs') or ''):
            key = key_match.group('key')
            value = key_match.group('escaped_value')
            # Unescape the value
            value = _PRE_YARN_HISTORY_ESCAPE_RE.sub(r'\1', value)
            fields[key] = value
            
        yield dict(
            num_lines=num_lines,
            start_line=start_line,
            type=record_type,
            fields=fields,
        )
