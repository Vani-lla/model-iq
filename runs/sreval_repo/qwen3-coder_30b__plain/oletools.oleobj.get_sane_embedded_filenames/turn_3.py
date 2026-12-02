def get_sane_embedded_filenames(filename, src_path, tmp_path, max_len, noname_index):
    candidates = []
    
    # Collect all candidates
    for candidate in (filename, src_path, tmp_path):
        # remove path component. Could be from linux, mac or windows
        idx = max(candidate.rfind('/'), candidate.rfind('\\'))
        candidate = candidate[idx+1:].strip()

        # sanitize
        candidate = sanitize_filename(candidate, max_len=max_len)

        if not candidate:
            continue    # skip whitespace-only

        candidates.append(candidate)
    
    # Check if any candidate has a valid suffix (contains a dot and is not just ".")
    has_valid_suffix = any('.' in candidate and candidate != '.' for candidate in candidates)
    
    # If no valid suffix found, include all sanitized candidates as options
    if not has_valid_suffix:
        for candidate in candidates:
            yield candidate
    else:
        # Only yield candidates with valid suffixes
        for candidate in candidates:
            if '.' in candidate and candidate != '.':
                yield candidate
