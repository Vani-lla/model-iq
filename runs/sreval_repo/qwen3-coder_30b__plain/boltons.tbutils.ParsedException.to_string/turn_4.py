def to_string(self):
    lines = [u'Traceback (most recent call last):']

    for frame in self.frames:
        lines.append(u'  File "%s", line %s, in %s' % (frame['filepath'],
                                                       frame['lineno'],
                                                       frame['funcname']))
        source_line = frame.get('source_line')
        if source_line:
            lines.append(u'    %s' % (source_line,))
    
    # If exception message exists, display type: message
    # Otherwise, display only the exception type
    if self.exc_msg is not None and self.exc_msg != '':
        lines.append(u'%s: %s' % (self.exc_type, self.exc_msg))
    else:
        lines.append(u'%s' % (self.exc_type,))
        
    return u'\n'.join(lines)
