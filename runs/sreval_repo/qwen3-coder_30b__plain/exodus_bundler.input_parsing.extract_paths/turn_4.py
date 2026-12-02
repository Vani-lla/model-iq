def extract_paths(content, existing_only=True):
    lines = [line.strip() for line in content.splitlines() if len(line.strip())]
    if not len(lines):
        return lines

    # The strace output will start with the exec call of its argument.
    strace_mode = extract_exec_path(lines[0]) is not None
    if not strace_mode:
        return lines

    # Extract files from `open()`, `openat()`, `exec()` and `stat()` calls.
    paths = set()
    for line in lines:
        path = extract_exec_path(line) or extract_open_path(line) or extract_stat_path(line)
        if path:
            # Exclude paths that are located within blacklisted directories
            is_blacklisted = False
            for blacklisted_dir in blacklisted_directories:
                if path.startswith(blacklisted_dir):
                    is_blacklisted = True
                    break
            if not is_blacklisted:
                # Only include paths that exist on the filesystem, are readable, and are not directories
                if os.path.exists(path) and os.access(path, os.R_OK) and not os.path.isdir(path):
                    paths.add(path)

    return list(paths)
