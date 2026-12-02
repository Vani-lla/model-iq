def extract_paths(content, existing_only=True):
    """Extract file paths from input text that contains either a plain file list or strace command output."""
    lines = [line.strip() for line in content.splitlines() if len(line.strip())]
    if not lines:
        return []

    # Check if this is strace output by testing the first line
    strace_mode = (extract_exec_path(lines[0]) is not None or 
                   extract_open_path(lines[0]) is not None or
                   extract_stat_path(lines[0]) is not None)

    paths = set()

    if strace_mode:
        # Parse strace output and extract paths from exec, open, openat, or stat calls
        for line in lines:
            path = (extract_exec_path(line) or 
                   extract_open_path(line) or 
                   extract_stat_path(line))
            if path:
                paths.add(path)
    else:
        # Treat as plain file list
        for line in lines:
            if not line.startswith('#'):  # Skip comments
                paths.add(line)

    # Filter paths based on existing_only flag and additional criteria
    filtered_paths = set()
    for path in paths:
        # Check if path exists, is readable, and is not a directory
        if os.path.exists(path) and os.access(path, os.R_OK) and not os.path.isdir(path):
            # Filter out blacklisted directories
            is_blacklisted = False
            for blacklisted_dir in blacklisted_directories:
                if path.startswith(blacklisted_dir):
                    is_blacklisted = True
                    break
            if not is_blacklisted:
                filtered_paths.add(path)

    return list(filtered_paths)
