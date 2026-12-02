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
        open_path = extract_open_path(line)
        stat_path = extract_stat_path(line)

        # If we found a path from strace parsing, add it
        if exec_path:
            paths.add(exec_path)
        elif open_path:
            paths.add(open_path)
        elif stat_path:
            paths.add(stat_path)
        else:
            # If no strace pattern matched, treat the line as a plain file path
            # Remove any trailing whitespace and check if it's a valid path
            path = line.strip()
            if path and not path.startswith('#'):  # Skip comments
                paths.add(path)

    # Filter paths based on existing_only flag
    if existing_only:
        paths = {path for path in paths if os.path.exists(path)}

    return list(paths)
