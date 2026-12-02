def get_sane_embedded_filenames(filename, src_path, tmp_path, max_len,
                                noname_index):
    """
    Generate a list of candidate filenames based on provided filename, source path,
    and temporary path inputs.

    :param filename: The original filename from the OLE object
    :param src_path: The source path from the OLE object
    :param tmp_path: The temp path from the OLE object
    :param max_len: Maximum length for generated filenames
    :param noname_index: Index to use when no filename is available
    :return: List of candidate filenames
    """
    candidates = []

    # Start with the filename if it exists and is not empty
    if filename and filename.strip():
        # Sanitize the filename
        sanitized = sanitize_filename(filename, max_len=max_len)
        if sanitized:
            candidates.append(sanitized)

    # Try to extract a filename from source path if available
    if src_path and src_path.strip():
        # Extract basename from source path
        src_basename = os.path.basename(src_path)
        if src_basename:
            sanitized = sanitize_filename(src_basename, max_len=max_len)
            if sanitized and sanitized not in candidates:
                candidates.append(sanitized)

    # Try to extract a filename from temp path if available
    if tmp_path and tmp_path.strip():
        # Extract basename from temp path
        tmp_basename = os.path.basename(tmp_path)
        if tmp_basename:
            sanitized = sanitize_filename(tmp_basename, max_len=max_len)
            if sanitized and sanitized not in candidates:
                candidates.append(sanitized)

    # If no candidates were generated, create a generic name with index
    if not candidates:
        candidates.append('NONAME_{0:03d}'.format(noname_index))

    return candidates
