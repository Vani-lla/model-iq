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
    buffered_data = self.buf.getvalue()
    self.buf = io.BytesIO()  # Reset buffer

    # If we have data in buffer, use it
    if len(buffered_data) >= size:
        # We have enough data in buffer
        self.buf.write(buffered_data[size:])  # Put extra back in buffer
        return buffered_data[:size]
    else:
        # We don't have enough data in buffer, so we need to read more
        data = buffered_data
        while len(data) < size:
            chunk = self.chunk()
            if not chunk:
                break
            data += chunk
            if len(data) >= size:
                break

        # Put extra data back in buffer
        if len(data) > size:
            extra = data[size:]
            self.buf.seek(0, os.SEEK_END)
            self.buf.write(extra)
            data = data[:size]

        return data
