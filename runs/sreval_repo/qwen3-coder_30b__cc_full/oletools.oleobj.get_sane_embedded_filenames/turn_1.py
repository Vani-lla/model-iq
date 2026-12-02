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
    if filename:
        # Sanitize and add the original filename
        sane_fname = sanitize_filename(filename, max_len=max_len)
        if sane_fname:
            candidates.append(sane_fname)

    # Try to extract name from source path
    if src_path:
        # Extract basename from source path
        src_basename = os.path.basename(src_path)
        if src_basename:
            sane_src_fname = sanitize_filename(src_basename, max_len=max_len)
            if sane_src_fname and sane_src_fname not in candidates:
                candidates.append(sane_src_fname)

    # Try to extract name from temp path
    if tmp_path:
        # Extract basename from temp path
        tmp_basename = os.path.basename(tmp_path)
        if tmp_basename:
            sane_tmp_fname = sanitize_filename(tmp_basename, max_len=max_len)
            if sane_tmp_fname and sane_tmp_fname not in candidates:
                candidates.append(sane_tmp_fname)

    # If no candidates were generated, create a generic name
    if not candidates:
        candidates.append('NONAME_{:03d}'.format(noname_index))

    # Ensure we don't exceed max_len for any candidate
    sanitized_candidates = []
    for candidate in candidates:
        # Try to preserve suffix when shortening
        shortened = shorten_filename(candidate, max_len)
        if shortened not in sanitized_candidates:
            sanitized_candidates.append(shortened)

    return sanitized_candidates
