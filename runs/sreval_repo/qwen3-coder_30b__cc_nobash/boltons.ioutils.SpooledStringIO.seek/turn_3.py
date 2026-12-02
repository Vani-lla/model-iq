def seek(self, pos, mode=0):
    self._checkClosed()
    # Seek to position from the start of the file
    if mode == os.SEEK_SET:
        self.buffer.seek(0)
        self._traverse_codepoints(0, pos)
        self._tell = pos
    # Seek to new position relative to current position
    elif mode == os.SEEK_CUR:
        start_pos = self.tell()
        self._traverse_codepoints(self.tell(), pos)
        self._tell = start_pos + pos
    elif mode == os.SEEK_END:
        self.buffer.seek(0)
        dest_position = self.len - pos
        self._traverse_codepoints(0, dest_position)
        self._tell = dest_position
    # Remove ValueError for invalid mode since it's prohibited
    return self.tell()
