def get_sane_embedded_filenames(filename, src_path, tmp_path, max_len, noname_index):
    suffixes = []
    candidates_without_suffix = []  # remember these as fallback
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

        yield candidate

    # parts with suffix not good enough? try those without one
    for candidate in candidates_without_suffix:
        yield candidate
    
    # if both suffixed and suffixless candidates are exhausted, generate random filenames
    if not suffixes and not candidates_without_suffix:
        # generate random filename with preserved suffix if any
        if suffixes:
            suffix = suffixes[0]
        else:
            suffix = ''
        
        # ensure the total length fits within max_len
        base_length = max_len - len(suffix) if len(suffix) < max_len else 0
        if base_length > 0:
            random_name = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=base_length))
            yield random_name + suffix
        elif len(suffix) <= max_len:
            yield suffix
