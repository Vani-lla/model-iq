def write(self, s):
        self._checkClosed()
        self.buffer.write(s.encode('utf-8'))
        self._tell = self.tell() + len(s)
