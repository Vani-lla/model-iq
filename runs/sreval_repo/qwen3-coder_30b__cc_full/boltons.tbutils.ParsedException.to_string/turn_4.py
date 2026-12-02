def to_string(self):
    """Format an exception and its traceback information into a string."""
    ret = 'Traceback (most recent call last):\n'
    for frame in self.frames:
        ret += '  File "%s", line %s, in %s\n' % (frame['filepath'],
                                                  frame['lineno'],
                                                  frame['funcname'])
        if 'source_line' in frame and frame['source_line']:
            ret += '    %s\n' % frame['source_line']
    if self.exc_msg:
        ret += '%s: %s\n' % (self.exc_type, self.exc_msg)
    else:
        ret += '%s\n' % (self.exc_type,)
    return ret
