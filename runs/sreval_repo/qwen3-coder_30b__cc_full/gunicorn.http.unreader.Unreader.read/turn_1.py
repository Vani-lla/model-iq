def read(self, size=None):
    # Read from the buffer first
    data = self.buf.read(size)

    # If we need more data and have a chunking method, get more
    if size is None or len(data) < size:
        while True:
            chunk = self.chunk()
            if not chunk:
                break
            data += chunk
            if size is not None and len(data) >= size:
                break

    # If size was specified and we have more data than requested,
    # we need to put the extra back into the buffer
    if size is not None and len(data) > size:
        extra = data[size:]
        self.buf.seek(0, os.SEEK_END)
        self.buf.write(extra)
        data = data[:size]

    return data
