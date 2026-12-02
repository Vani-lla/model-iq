def write(self, s):
    self._checkClosed()
    if not isinstance(s, text_type):
        raise TypeError("{} expected, got {}".format(
            text_type.__name__,
            type(s).__name__
        ))
    
    if self.tell() + len(s) >= self._max_size:
        self.rollover()
    self.buffer.write(s)
