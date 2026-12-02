def du(self, path_glob):
    try:
        stdout = self.invoke_hadoop(['fs', '-du', path_glob],
                                    return_stdout=True,
                                    ok_returncodes=[0, 1, 255])
    except CalledProcessError:
        # If the command fails (e.g., file doesn't exist), return 0
        return 0

    if not stdout.strip():
        # If there's no output, return 0 (file or directory doesn't exist)
        return 0

    try:
        total_size = 0
        for line in stdout.split(b'\n'):
            line = line.strip()
            if not line:
                continue
            # Each line from 'hadoop fs -du' is formatted as: <size> <path>
            fields = line.split(None, 1)  # Split on whitespace, max 2 parts
            if len(fields) >= 1:
                size = int(fields[0])
                total_size += size
        return total_size
    except (ValueError, TypeError, IndexError) as ex:
        raise IOError(
            'Unexpected output from hadoop fs -du command: %r' % stdout)
