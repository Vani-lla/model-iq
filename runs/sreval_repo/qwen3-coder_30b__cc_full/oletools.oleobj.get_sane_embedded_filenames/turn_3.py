def get_sane_embedded_filenames(filename, src_path, tmp_path, max_len,
                                noname_index):
    """
    Generate a list of candidate filenames based on provided filename, source path,
    and temporary path inputs.

    :param filename: original filename from OLE object
    :param src_path: source path from OLE object
    :param tmp_path: temp path from OLE object
    :param max_len: maximum length for generated filenames
    :param noname_index: index to use when no name is provided
    :return: list of candidate filenames
    """
    candidates = []

    # Try to extract meaningful names from the available paths
    for input_path in (filename, src_path, tmp_path):
        if not input_path:
            continue

        # Extract basename from path (handling both forward and backward slashes)
        idx = max(input_path.rfind('/'), input_path.rfind('\\'))
        candidate_name = input_path[idx+1:].strip() if idx != -1 else input_path.strip()

        if not candidate_name:
            continue

        # Sanitize the filename
        sanitized_name = sanitize_filename(candidate_name, max_len=max_len)

        # Only add if it's not already in candidates and not empty
        if sanitized_name and sanitized_name not in candidates:
            candidates.append(sanitized_name)

    # If no candidates were generated, create a generic name
    if not candidates:
        candidates.append('NONAME_{:03d}'.format(noname_index))

    # If no candidates have a suffix but we have candidates, add sanitized versions without suffix as fallbacks
    # Check if any candidate has a suffix (contains a dot)
    has_suffix = any('.' in candidate for candidate in candidates)

    if not has_suffix and candidates:
        # Add versions without suffixes as additional options
        suffixless_candidates = []
        for candidate in candidates:
            # Remove the suffix if present
            name_without_suffix = candidate.rsplit('.', 1)[0] if '.' in candidate else candidate
            # Sanitize again to ensure it's within limits
            sanitized_no_suffix = sanitize_filename(name_without_suffix, max_len=max_len)
            if sanitized_no_suffix and sanitized_no_suffix not in candidates and sanitized_no_suffix not in suffixless_candidates:
                suffixless_candidates.append(sanitized_no_suffix)

        # Add the suffixless candidates to the list
        candidates.extend(suffixless_candidates)

    return candidates
