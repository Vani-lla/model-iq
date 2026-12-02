def read(self, size=None):
    # Read from the buffer first
    data = self.buf.read(size)

    # If we need more data and size is specified
    if size is not None and len(data) < size:
        while len(data) < size:
            chunk = self.chunk()
            if not chunk:
                break
            data += chunk
            if len(data) >= size:
                break

    # If size is None, read all available data
    elif size is None:
        while True:
            chunk = self.chunk()
            if not chunk:
                break
            data += chunk

    return data
