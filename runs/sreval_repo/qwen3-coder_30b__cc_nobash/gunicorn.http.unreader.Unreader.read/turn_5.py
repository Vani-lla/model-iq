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

    # For positive size, read exactly 'size' bytes
    # First, read what's already in the buffer
    data = self.buf.read(size)

    # If we don't have enough data, fetch more
    if len(data) < size:
        while len(data) < size:
            chunk = self.chunk()
            if not chunk:
                break
            data += chunk
            if len(data) >= size:
                break

    # Preserve any leftover data in the buffer for future reads
    if len(data) > size:
        # Put the extra data back into the buffer
        extra_data = data[size:]
        self.buf = io.BytesIO()
        self.buf.write(extra_data)
        data = data[:size]

    return data
