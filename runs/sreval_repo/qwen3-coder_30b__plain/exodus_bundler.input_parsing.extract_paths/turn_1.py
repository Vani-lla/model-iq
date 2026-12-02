def extract_paths(content, existing_only=True):
    """Extract file paths from input text that contains either a plain file list or strace command output.
    
    Args:
        content (str): Input text containing file paths
        existing_only (bool): If True, only return paths that exist on the filesystem
        
    Returns:
        list: List of extracted file paths
    """
    paths = set()
    
    # Handle plain file list (one path per line)
    if not content.strip().startswith('execve') and not content.strip().startswith('open'):
        # Split by lines and process each line
        for line in content.strip().split('\n'):
            line = line.strip()
            if line and not any(line.startswith(prefix) for prefix in blacklisted_directories):
                paths.add(line)
    else:
        # Handle strace output
        for line in content.strip().split('\n'):
            line = line.strip()
            if not line:
                continue
                
            # Try to extract from execve calls
            exec_path = extract_exec_path(line)
            if exec_path:
                paths.add(exec_path)
                continue
                
            # Try to extract from open calls
            open_path = extract_open_path(line)
            if open_path:
                paths.add(open_path)
                continue
                
            # Try to extract from stat calls
            stat_path = extract_stat_path(line)
            if stat_path:
                paths.add(stat_path)
                continue
    
    # Filter out non-existing files if requested
    if existing_only:
        paths = {path for path in paths if os.path.exists(path) or os.path.isdir(path)}
    
    return list(paths)
