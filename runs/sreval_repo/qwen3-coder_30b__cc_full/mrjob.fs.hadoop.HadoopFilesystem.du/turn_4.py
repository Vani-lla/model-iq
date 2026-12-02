def du(self, path_glob):
    """Calculate the total size of a file or directory in the Hadoop filesystem.

    Args:
        path_glob: Path to file or directory

    Returns:
        int: Total size in bytes (0 if file/directory doesn't exist)

    Raises:
        IOError: If the Hadoop command succeeds but output format is unexpected
    """
    # Use hadoop fs -du command to get disk usage
    args = ['fs', '-du', '-s', path_glob]

    try:
        stdout = self.invoke_hadoop(args, return_stdout=True,
                                    ok_stderr=[_HADOOP_LS_NO_SUCH_FILE])
    except CalledProcessError:
        # If the command fails (e.g., file doesn't exist), return 0
        return 0

    # Parse the output - it should be a single line with the size followed by the path
    if stdout:
        line = stdout.strip().decode('utf-8')
        if line:
            # The format is "size path"
            parts = line.split(None, 1)
            if len(parts) >= 1:
                try:
                    return int(parts[0])
                except ValueError:
                    pass

    # If we couldn't parse the output, raise IOError with raw output
    raise IOError("Could not parse size from hadoop fs -du output: %r" % stdout)
