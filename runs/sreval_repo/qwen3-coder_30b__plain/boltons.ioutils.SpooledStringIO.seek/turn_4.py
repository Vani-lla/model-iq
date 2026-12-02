def seek(self, pos, mode=0):
    self._checkClosed()
    
    # Validate mode parameter
    if mode not in (0, 1, 2):
        raise ValueError(
            "Invalid whence ({0}, should be 0, 1, or 2)".format(mode)
        )
    
    if mode == 0:  # os.SEEK_SET - from the beginning
        target_pos = pos
        if target_pos < 0:
            raise ValueError("Seek before beginning")
        self.buffer.seek(target_pos)
        self._tell = target_pos
    elif mode == 1:  # os.SEEK_CUR - from current position
        current_pos = self.tell()
        target_pos = current_pos + pos
        if target_pos < 0:
            raise ValueError("Seek before beginning")
        self.buffer.seek(target_pos)
        self._tell = target_pos
    elif mode == 2:  # os.SEEK_END - from the end
        total_length = self.len
        target_pos = total_length + pos
        if target_pos < 0:
            raise ValueError("Seek before beginning")
        self.buffer.seek(target_pos)
        self._tell = target_pos
    return self.tell()
