def write(self, s):
    self.buffer.write(s.encode('utf-8'))
    self._tell = self.tell() + len(s)
