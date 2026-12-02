def get_sane_embedded_filenames(filename, src_path, tmp_path, max_len, noname_index):
    import random
    MAX_FILENAME_ATTEMPTS = 10

    suffixes = []
    candidates_without_suffix = []  # remember these as fallback
    candidates = []

    for candidate in (filename, src_path, tmp_path):
        # remove path component. Could be from linux, mac or windows
        idx = max(candidate.rfind('/'), candidate.rfind('\\'))
        candidate = candidate[idx+1:].strip()

        # sanitize
        candidate = sanitize_filename(candidate, max_len=max_len)

        if not candidate:
            continue    # skip whitespace-only

        # identify suffix. Dangerous suffixes are all short
        idx = candidate.rfind('.')
        if idx == -1:
            candidates_without_suffix.append(candidate)
            continue
        elif idx < len(candidate)-5:
            candidates_without_suffix.append(candidate)
            continue

        # remember suffix
        suffixes.append(candidate[idx:])

        candidates.append(candidate)

    # parts with suffix not good enough? try those without one
    for candidate in candidates_without_suffix:
        candidates.append(candidate)

    # then try random
    suffixes.append('')  # ensure there is something in there
    for _ in range(MAX_FILENAME_ATTEMPTS):
        for suffix in suffixes:
            leftover_len = max_len - len(suffix)
            if leftover_len < 1:
                continue
            name = ''.join(random.sample('abcdefghijklmnopqrstuvwxyz',
                                         min(26, leftover_len)))
            candidates.append(name + suffix)

    # still not returned? Then we have to make up a name ourselves
    # do not care any more about max_len (maybe it was 0 or negative)
    if not candidates:
        candidates.append('oleobj_%03d' % noname_index)

    return candidates
