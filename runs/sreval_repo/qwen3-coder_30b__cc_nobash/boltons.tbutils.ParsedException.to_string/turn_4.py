def to_string(self):
    """Format an exception and its traceback information into a string."""
    result = []

    # Add traceback header
    result.append('Traceback (most recent call last):')

    # Add each frame
    for frame in self.frames:
        filepath = frame.get('filepath', '')
        lineno = frame.get('lineno', '')
        funcname = frame.get('funcname', '<unknown>')
        source_line = frame.get('source_line', '')

        result.append('  File "%s", line %s, in %s' % (filepath, lineno, funcname))
        if source_line:
            result.append('    %s' % source_line)

    # Add exception type and message
    if self.exc_msg:
        result.append('%s: %s' % (self.exc_type, self.exc_msg))
    else:
        result.append('%s' % self.exc_type)

    return '\n'.join(result)
