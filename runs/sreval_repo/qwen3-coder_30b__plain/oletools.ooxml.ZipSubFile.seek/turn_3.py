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

    # Check if the new position is before the start of the file (negative)
    if new_pos < 0:
        raise ValueError("attempt to seek to negative position {0}".format(new_pos))
    
    # Simply set the position
    self.pos = new_pos
