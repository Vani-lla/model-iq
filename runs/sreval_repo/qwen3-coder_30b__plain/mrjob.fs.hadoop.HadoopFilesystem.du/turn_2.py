def du(self, path_glob):
    try:
        stdout = self.invoke_hadoop(['fs', '-du', path_glob],
                                    return_stdout=True,
                                    ok_returncodes=[0, 1, 255])
    except CalledProcessError:
        raise IOError('Failed to execute hadoop fs -du command')

    # Check if the output indicates the file/directory doesn't exist
    if not stdout.strip():
        # If stdout is empty, it likely means the file/directory doesn't exist
        return 0

    try:
        return sum(int(line.split()[0])
                   for line in stdout.split(b'\n')
                   if line.strip())
    except (ValueError, TypeError, IndexError):
        raise IOError(
            'Unexpected output from hadoop fs -du: %r' % stdout)
