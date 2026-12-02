def seek(self, pos, mode=0):
    self._checkClosed()

    # Calculate new position based on mode (in codepoints)
    if mode == 0:
        # SEEK_SET - absolute position from start
        new_pos = pos
    elif mode == 1:
        # SEEK_CUR - relative to current position  
        new_pos = self._tell + pos
    elif mode == 2:
        # SEEK_END - relative to end of file
        new_pos = self.len + pos
    else:
        raise ValueError("Invalid mode")

    # Ensure we don't seek before the beginning of the file
    if new_pos < 0:
        new_pos = 0

    # Reset buffer to beginning and traverse to desired position
    current_buffer_pos = self.buffer.tell()
    try:
        self.buffer.seek(0)
        self._traverse_codepoints(0, new_pos)
        self._tell = new_pos
    except Exception:
        # Restore original buffer position if anything goes wrong
        self.buffer.seek(current_buffer_pos)
        raise

    return self._tell
