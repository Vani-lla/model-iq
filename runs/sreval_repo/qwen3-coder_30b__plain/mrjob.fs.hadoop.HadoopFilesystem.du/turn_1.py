def du(self, path_glob):
    """Calculate the total size of a file or directory in the Hadoop filesystem.

    Args:
        path_glob: Path to file or directory (can include wildcards)

    Returns:
        int: Total size in bytes
    """
    # Use hadoop fs -du command to get disk usage
    args = ['fs', '-du', '-s', path_glob]
    
    stdout = self.invoke_hadoop(args, return_stdout=True)
    
    if not stdout:
        return 0
    
    # Parse the output - it should be like "123456789 /path/to/file"
    # We want the first number which is the size
    try:
        size_str = stdout.split()[0]
        return int(size_str)
    except (IndexError, ValueError):
        # If parsing fails, return 0
        return 0
