def get_sane_embedded_filenames(filename, src_path, tmp_path, max_len,
                                noname_index):
    """
    Generate a list of candidate filenames based on provided filename, source path, and temporary path inputs.

    :param filename: The original filename
    :param src_path: The source path
    :param tmp_path: The temporary path
    :param max_len: Maximum length for the filename
    :param noname_index: Index to use when no filename is provided
    :return: List of candidate filenames
    """
    candidates = []
    
    # If we have a filename, try to sanitize it
    if filename:
        sanitized = sanitize_filename(filename, max_len=max_len)
        if sanitized:
            candidates.append(sanitized)
    
    # If we have a source path, try to extract a filename from it
    if src_path:
        src_fname = os.path.basename(src_path)
        if src_fname:
            sanitized = sanitize_filename(src_fname, max_len=max_len)
            if sanitized and sanitized not in candidates:
                candidates.append(sanitized)
    
    # If we have a temp path, try to extract a filename from it
    if tmp_path:
        tmp_fname = os.path.basename(tmp_path)
        if tmp_fname:
            sanitized = sanitize_filename(tmp_fname, max_len=max_len)
            if sanitized and sanitized not in candidates:
                candidates.append(sanitized)
    
    # If we have no filename at all, generate a default one
    if not candidates:
        candidates.append('ole_object_{0:03d}'.format(noname_index))
    
    return candidates
