def seek(self, pos, mode=0):
    self._checkClosed()
    return self.buffer.seek(pos, mode)
