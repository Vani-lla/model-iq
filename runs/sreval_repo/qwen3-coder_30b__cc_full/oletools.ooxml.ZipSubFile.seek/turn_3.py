def seek(self, pos, offset=io.SEEK_SET):
    """
    Reposition the read pointer within a ZipSubFile instance to a specified position.

    Args:
        pos (int): The position to seek to
        offset (int): The reference point for seeking (io.SEEK_SET, io.SEEK_CUR, or io.SEEK_END)

    Returns:
        int: The new absolute position within the file

    Raises:
        IOError: If the file is closed or if seeking would result in a negative position
        ValueError: If an invalid seek offset is provided
    """
    if self.handle is None:
        raise IOError('seek on closed handle')

    # Calculate the target position based on offset
    if offset == io.SEEK_SET:
        new_pos = pos
    elif offset == io.SEEK_CUR:
        new_pos = self.pos + pos
    elif offset == io.SEEK_END:
        new_pos = self.size + pos
    else:
        raise ValueError('Invalid seek offset')

    # Check for negative position
    if new_pos < 0:
        raise IOError('Cannot seek to negative position')

    # If we're seeking to the current position, do nothing
    if new_pos == self.pos:
        return self.pos

    # If we're seeking beyond the end, set to end and return
    if new_pos >= self.size:
        self.pos = self.size
        return self.pos

    # If we're seeking to a position that's close to current position,
    # just skip forward or backward using read()
    if 0 <= new_pos < self.size:
        # Calculate how much to skip
        to_skip = new_pos - self.pos

        # If we're going backwards, we need to reset and start over
        if to_skip < 0:
            self.reset()
            self._seek_skip(new_pos)
        else:
            # Going forward, just skip the difference
            self._seek_skip(to_skip)

    return self.pos
