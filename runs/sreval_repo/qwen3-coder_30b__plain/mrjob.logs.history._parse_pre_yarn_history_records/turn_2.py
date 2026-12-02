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
        # Extract the record type from the first line
        record_type_match = _PRE_YARN_HISTORY_RECORD.match(record_str)
        if not record_type_match:
            continue
            
        record_type = record_type_match.group(0).split()[0]
        
        # Parse key-value pairs
        fields = {}
        for match in _PRE_YARN_HISTORY_KEY_PAIR.finditer(record_str):
            key = match.group('key')
            escaped_value = match.group('escaped_value')
            
            # Unescape the value (double-escaped)
            unescaped_value = _PRE_YARN_HISTORY_ESCAPE_RE.sub(
                r'\1', escaped_value)
            
            fields[key] = unescaped_value
            
        yield dict(
            record_str=record_str,
            num_lines=num_lines,
            start_line=start_line,
            type=record_type,
            fields=fields
        )
