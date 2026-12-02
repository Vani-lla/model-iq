def du(self, path_glob):
    """Calculate the total size of a file or directory in the Hadoop filesystem.

    Args:
        path_glob: Path to file or directory

    Returns:
        int: Total size in bytes
    """
    # Use hadoop fs -du command to get disk usage
    args = ['fs', '-du', path_glob]

    try:
        stdout = self.invoke_hadoop(args, return_stdout=True)
    except CalledProcessError:
        raise IOError("Could not calculate disk usage for %s" % path_glob)

    # Parse the output - it should be a list of (size, path) pairs
    total_size = 0
    for line in BytesIO(stdout):
        line = line.rstrip(b'\r\n')
        if not line:
            continue

        # Each line is formatted as: <size> <path>
        fields = line.split(b' ', 1)
        if len(fields) >= 1:
            try:
                size = int(fields[0])
                total_size += size
            except ValueError:
                # Skip lines that don't have a valid size
                continue

    return total_size
