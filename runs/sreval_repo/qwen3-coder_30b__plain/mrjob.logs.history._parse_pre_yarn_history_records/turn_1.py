def _parse_pre_yarn_history_records(lines):
    """Parse pre-YARN history file lines and yield records.

    Each record is a dictionary with the keys:
    - 'type': type of record (e.g. 'Job', 'Task', 'MapAttempt', 'ReduceAttempt')
    - 'fields': dictionary of key-value pairs from the record
    - 'start_line': first line number of this record (0-indexed)
    - 'num_lines': number of lines in this record
    """
    # join all lines into one string for regex matching
    text = '\n'.join(lines)
    
    # find all records using the regex pattern
    for match in _PRE_YARN_HISTORY_RECORD.finditer(text):
        record_type = match.group('type')
        start_line = text[:match.start()].count('\n')
        num_lines = 1  # will be updated below
        
        # extract key-value pairs
        fields = {}
        key_pairs = match.group('key_pairs')
        if key_pairs:
            for kp_match in _PRE_YARN_HISTORY_KEY_PAIR.finditer(key_pairs):
                key = kp_match.group('key')
                escaped_value = kp_match.group('escaped_value')
                # unescape the value
                value = _PRE_YARN_HISTORY_ESCAPE_RE.sub(
                    lambda m: m.group(1), escaped_value)
                fields[key] = value
        
        # find the end of this record (next record or end of text)
        next_match = _PRE_YARN_HISTORY_RECORD.search(text, match.end())
        if next_match:
            num_lines = text[start_line * 80:].count('\n') + 1
        else:
            # last record in file
            num_lines = len(lines) - start_line
            
        yield dict(
            type=record_type,
            fields=fields,
            start_line=start_line,
            num_lines=num_lines)
