def seek(self, pos, offset=io.SEEK_SET):
    if offset == io.SEEK_SET:
        new_pos = pos
    elif offset == io.SEEK_CUR:
        new_pos = self.pos + pos
    elif offset == io.SEEK_END:
        new_pos = self.size + pos
    else:
        raise ValueError("invalid offset {0}, need SEEK_* constant"
                         .format(offset))

    # now get to that position, doing reads and resets as necessary
    if new_pos < 0:
        # print('ZipSubFile: Error: seek to {}'.format(new_pos))
        raise IOError('Seek beyond start of file not allowed')
    elif new_pos < self.pos:
        # Seeking backwards - reset and skip forward
        self.reset()
        # Skip forward to the desired position
        while self.pos < new_pos:
            # Read in chunks to efficiently skip forward
            chunk_size = min(self.CHUNK_SIZE, new_pos - self.pos)
            self.read(chunk_size)
    else:
        # Seeking forward - just read until we reach the desired position
        while self.pos < new_pos:
            chunk_size = min(self.CHUNK_SIZE, new_pos - self.pos)
            self.read(chunk_size)
