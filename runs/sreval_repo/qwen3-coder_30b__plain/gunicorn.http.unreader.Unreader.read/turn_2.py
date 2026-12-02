def read(self, size=None):
    if size is not None:
        if not isinstance(size, int):
            raise TypeError("size must be an integer")
        if size == 0:
            return b""
        if size < 0:
            size = None

    self.buf.seek(0, os.SEEK_END)

    if size is None and self.buf.tell():
        ret = self.buf.getvalue()
        self.buf = io.BytesIO()
        return ret
    if size is None:
        d = self.chunk()
        return d

    while self.buf.tell() < size:
        chunk = self.chunk()
        if not chunk:
            ret = self.buf.getvalue()
            self.buf = io.BytesIO()
            return ret
        self.buf.write(chunk)
    data = self.buf.getvalue()
    self.buf = io.BytesIO()
    self.buf.write(data[size:])
    return data[:size]
