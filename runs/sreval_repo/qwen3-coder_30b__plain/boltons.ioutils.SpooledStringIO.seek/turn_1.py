def seek(self, pos, mode=0):
    self._checkClosed()
    if mode == 0:
        # Seek from beginning
        self._tell = pos
    elif mode == 1:
        # Seek from current position
        self._tell += pos
    elif mode == 2:
        # Seek from end
        self._tell = self.len + pos
    else:
        raise ValueError("Invalid mode")
    
    # Ensure we don't seek beyond the buffer
    if self._tell < 0:
        self._tell = 0
    elif self._tell > self.len:
        self._tell = self.len
    
    # Handle the actual buffer seeking
    if self._rolled:
        # If rolled to a file, use the file's seek
        return self.buffer.seek(self._tell, 0)
    else:
        # If still in memory buffer, we need to handle the conversion
        # Since we're tracking position manually for string IO,
        # we just update our internal position
        return self._tell
