def write(self, s):
    self._checkClosed()
    if not isinstance(s, text_type):
        raise TypeError("{} expected, got {}".format(
            text_type.__name__,
            type(s).__name__
        ))
    
    # Check if writing this string would exceed the max size
    current_pos = self.tell()
    utf8_length = len(s.encode('utf-8'))
    
    if current_pos + utf8_length >= self._max_size:
        self.rollover()
    
    self.buffer.write(s.encode('utf-8'))
    # Update the buffer's position to reflect the new write
    self.buffer.seek(current_pos + utf8_length, os.SEEK_SET)
    self._tell = current_pos + utf8_length
