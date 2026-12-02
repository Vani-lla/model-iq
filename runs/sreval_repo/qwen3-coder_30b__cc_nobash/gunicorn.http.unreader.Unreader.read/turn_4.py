def read(self, size=None):
    # Type check for size parameter
    if size is not None and not isinstance(size, int):
        raise TypeError("size must be an integer or None")

    # If size is zero, return empty byte string without reading
    if size == 0:
        return b""

    # If size is negative or None, read all remaining data
    if size is None or size < 0:
        # Read all available data from buffer
        data = self.buf.getvalue()
        self.buf = io.BytesIO()  # Reset the buffer

        # Then read any additional data from chunk()
        while True:
            chunk = self.chunk()
            if not chunk:
                break
            data += chunk
        return data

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
