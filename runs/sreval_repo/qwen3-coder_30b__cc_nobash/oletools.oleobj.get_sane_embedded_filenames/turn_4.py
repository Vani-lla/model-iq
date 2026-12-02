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
    import random
    import string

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

    # If no candidates have a valid suffix but we have candidates,
    # include sanitized candidates without suffix as additional options
    # (this handles cases where sanitize_filename might have removed suffixes)
    candidates_with_suffix = [c for c in candidates if '.' in c and not c.endswith('.')]
    if not candidates_with_suffix and candidates:
        # Add versions without suffix for all candidates that don't already have them
        additional_candidates = []
        for candidate in candidates:
            # If the candidate doesn't have a suffix, we can add it as an additional option
            # (though this is more of a fallback since sanitize_filename should preserve suffixes)
            if '.' not in candidate:
                additional_candidates.append(candidate)
        candidates.extend(additional_candidates)

    # If all candidates are exhausted and we still need more, generate random filenames
    # with preserved suffixes when possible
    if len(candidates) == 0:
        # Try to extract a suffix from the original inputs
        suffix = ''
        for input_str in [filename, src_path, tmp_path]:
            if input_str and '.' in input_str:
                # Find the last dot and get everything after it as suffix
                last_dot_idx = input_str.rfind('.')
                if last_dot_idx != -1 and last_dot_idx < len(input_str) - 1:
                    potential_suffix = input_str[last_dot_idx:]
                    # Only accept common file extensions (not too short, not too long)
                    if 2 <= len(potential_suffix) <= 10 and potential_suffix.count('.') == 0:
                        suffix = potential_suffix
                        break

        # Generate random filename with preserved suffix
        if suffix:
            # Create a random name with the suffix, ensuring it fits within max_len
            name_part_length = max_len - len(suffix) if max_len > len(suffix) else 1
            random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=name_part_length))
            candidates.append(random_name + suffix)
        else:
            # Generate a completely random filename
            random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=max_len if max_len > 0 else 8))
            candidates.append(random_name)

    return candidates
