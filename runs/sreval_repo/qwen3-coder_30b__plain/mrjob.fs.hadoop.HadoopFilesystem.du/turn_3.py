def du(self, path_glob):
    try:
        stdout = self.invoke_hadoop(['fs', '-du', path_glob],
                                    return_stdout=True,
                                    ok_returncodes=[0, 1, 255])
    except CalledProcessError:
        return 0

    if not stdout:
        return 0

    total_size = 0
    # Parse the output from hadoop fs -du
    # Output format: <size> <path>
    for line in stdout.split(b'\n'):
        if line.strip():
            try:
                # Split on whitespace and take the first field as size
                parts = line.strip().split()
                if parts:
                    size = int(parts[0])
                    total_size += size
            except (ValueError, IndexError):
                # If we can't parse a line, continue with others
                continue
    
    return total_size
