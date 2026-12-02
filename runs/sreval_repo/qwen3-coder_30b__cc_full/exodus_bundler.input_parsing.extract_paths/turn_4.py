def extract_paths(content, existing_only=True):
    """Extract file paths from input text that contains either a plain file list or strace command output."""
    paths = set()

    # Split content into lines
    lines = content.strip().split('\n')

    for line in lines:
        # Skip empty lines
        if not line.strip():
            continue

        # Try to extract path from strace-style output
        exec_path = extract_exec_path(line)
        if exec_path:
            paths.add(exec_path)
            continue

        open_path = extract_open_path(line)
        if open_path:
            paths.add(open_path)
            continue

        stat_path = extract_stat_path(line)
        if stat_path:
            paths.add(stat_path)
            continue

        # If we can't parse it as strace output, treat it as a plain file path
        # Remove any trailing whitespace and add to paths
        line = line.strip()
        if line:
            paths.add(line)

    # Filter out non-existing files if requested
    if existing_only:
        paths = {path for path in paths if os.path.exists(path)}

    # Filter out non-readable or directory files
    filtered_paths = set()
    for path in paths:
        # Check if it's a readable file (not a directory)
        if os.path.isfile(path) and os.access(path, os.R_OK):
            filtered_paths.add(path)

    # Filter out blacklisted directories
    final_paths = set()
    for path in filtered_paths:
        # Check if path is within any blacklisted directory
        is_blacklisted = False
        for blacklisted_dir in blacklisted_directories:
            if path.startswith(blacklisted_dir):
                is_blacklisted = True
                break
        if not is_blacklisted:
            final_paths.add(path)

    return list(final_paths)
