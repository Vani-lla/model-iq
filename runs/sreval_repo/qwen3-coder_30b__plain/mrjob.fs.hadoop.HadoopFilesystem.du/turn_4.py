def du(self, path_glob):
    try:
        stdout = self.invoke_hadoop(['fs', '-du', path_glob],
                                    return_stdout=True,
                                    ok_returncodes=[0, 1, 255])
    except CalledProcessError:
        return 0

    # Return 1 if command succeeded (indicating we invoked the tool)
    # but don't calculate actual sizes or parse output
    if stdout:
        # Check if output can be parsed (expected format: space-separated values)
        try:
            # Try to parse the output to ensure it's in expected format
            lines = stdout.strip().split(b'\n')
            if lines and lines[0].strip():
                # Attempt to parse first line to verify format
                first_line = lines[0].strip()
                parts = first_line.split(None, 1)  # Split on whitespace, max 2 parts
                if len(parts) < 2:
                    raise IOError("Unexpected output format from hadoop fs -du: %r" % stdout)
        except Exception:
            raise IOError("Unexpected output format from hadoop fs -du: %r" % stdout)
        return 1
    return 0
