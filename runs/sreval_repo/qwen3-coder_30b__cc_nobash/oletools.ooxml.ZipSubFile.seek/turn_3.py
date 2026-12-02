def seek(self, pos, offset=io.SEEK_SET):
    """
    Reposition the read pointer within a ZipSubFile instance to a specified position.

    Args:
        pos (int): The position to seek to
        offset (int): The reference point for seeking (io.SEEK_SET, io.SEEK_CUR, or io.SEEK_END)

    Returns:
        int: The new absolute position

    Raises:
        IOError: If the file is closed
        ValueError: If an invalid seek offset is provided
    """
    if self.handle is None:
        raise IOError('seek on closed handle')

    # Calculate the target position based on offset
    if offset == io.SEEK_SET:
        # Absolute positioning from beginning
        target_pos = pos
    elif offset == io.SEEK_CUR:
        # Relative positioning from current position
        target_pos = self.pos + pos
    elif offset == io.SEEK_END:
        # Relative positioning from end of file
        target_pos = self.size + pos
    else:
        raise ValueError('Invalid seek offset')

    # Raise error if attempting to seek before start of file (negative position)
    if target_pos < 0:
        raise IOError('Cannot seek before start of file')

    # Ensure target_pos is within valid bounds [0, size]
    target_pos = max(0, min(target_pos, self.size))

    # If we're already at the target position, do nothing
    if target_pos == self.pos:
        return self.pos

    # If seeking to a position beyond the current position, skip forward
    if target_pos > self.pos:
        to_skip = target_pos - self.pos
        self._seek_skip(to_skip)
    else:
        # If seeking backward, we need to reset and re-read from beginning
        # This is necessary because ZipFile handles are not seekable
        self.reset()
        if target_pos > 0:
            self._seek_skip(target_pos)

    return self.pos
