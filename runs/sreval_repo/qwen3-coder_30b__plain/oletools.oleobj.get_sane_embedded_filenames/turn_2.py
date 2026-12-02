def get_sane_embedded_filenames(filename, src_path, tmp_path, max_len, noname_index):
    candidates = []
    for candidate in (filename, src_path, tmp_path):
        # remove path component. Could be from linux, mac or windows
        idx = max(candidate.rfind('/'), candidate.rfind('\\'))
        candidate = candidate[idx+1:].strip()

        if not candidate:
            continue    # skip whitespace-only

        candidates.append(candidate)

    # yield all candidates as-is without any processing
    for candidate in candidates:
        # sanitize the filename and ensure it doesn't exceed max_len
        sanitized = sanitize_filename(candidate, max_len=max_len)
        if sanitized:  # only yield non-empty results
            yield sanitized

    # if no candidates found, yield the noname_index pattern
    if not candidates:
        yield 'oleobj_%03d' % noname_index
