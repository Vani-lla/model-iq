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
    else:
        # Simply set the position without any special handling
        self.pos = new_pos
