def read(self, size=None):
    # Validate size parameter if provided
    if size is not None and not isinstance(size, int):
        raise TypeError("size must be an integer or None")

    if size == 0:
        return b""

    if size is not None and size < 0:
        size = None

    # Handle the case where we want to read all data (size=None)
    if size is None:
        # Read any buffered data first
        buffered_data = self.buf.getvalue()
        self.buf = io.BytesIO()  # Reset buffer

        # Then read from chunks until no more data
        chunk_data = b""
        while True:
            chunk = self.chunk()
            if not chunk:
                break
            chunk_data += chunk

        return buffered_data + chunk_data

    # Handle normal size reading
    # Read from the buffer first
    data = self.buf.read(size)

    # If we need more data and have a chunking method, get more
    if len(data) < size:
        while True:
            chunk = self.chunk()
            if not chunk:
                break
            data += chunk
            if len(data) >= size:
                break

    # If size was specified and we have more data than requested,
    # we need to put the extra back into the buffer
    if len(data) > size:
        extra = data[size:]
        self.buf.seek(0, os.SEEK_END)
        self.buf.write(extra)
        data = data[:size]

    return data
