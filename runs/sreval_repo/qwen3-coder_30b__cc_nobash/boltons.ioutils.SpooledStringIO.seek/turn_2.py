def seek(self, pos, mode=0):
    self._checkClosed()
    # Only support SEEK_SET mode (mode=0)
    if mode == 0:  # os.SEEK_SET
        self.buffer.seek(0)
        self._traverse_codepoints(0, pos)
        self._tell = pos
    else:
        raise ValueError(
            "Invalid whence ({0}, should be 0)".format(mode)
        )
    return self.tell()
