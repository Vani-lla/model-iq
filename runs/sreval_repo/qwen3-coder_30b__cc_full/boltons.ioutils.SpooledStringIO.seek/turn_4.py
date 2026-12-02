def seek(self, pos, mode=0):
    self._checkClosed()
    # Raise ValueError for invalid mode
    if mode not in (os.SEEK_SET, os.SEEK_CUR, os.SEEK_END):
        raise ValueError(
            "Invalid whence ({0}, should be 0, 1, or 2)".format(mode)
        )
    # Only implement ValueError for invalid mode
    # All other seeking functionality is prohibited
    return self.tell()
