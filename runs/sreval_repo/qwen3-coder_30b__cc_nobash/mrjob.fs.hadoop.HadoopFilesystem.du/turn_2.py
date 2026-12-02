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
        return sum(int(line.split()[0])
                   for line in stdout.split(b'\n')
                   if line.strip())
    except (ValueError, TypeError, IndexError):
        raise IOError(
            'Unexpected output from hadoop fs -du: %r' % stdout)
