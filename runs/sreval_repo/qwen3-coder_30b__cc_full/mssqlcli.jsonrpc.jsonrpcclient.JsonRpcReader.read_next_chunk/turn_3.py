def read_next_chunk(self):
    """
    Read a chunk of data from the output stream and store it in the buffer.
    Returns True if data was successfully read, False if no more data is available.
    """
    # Check if we need to resize the buffer based on the threshold
    bytes_available = len(self.buffer) - self.buffer_end_offset
    if bytes_available < (len(self.buffer) * self.BUFFER_RESIZE_TRIGGER):
        # Resize buffer when available space falls below threshold
        new_buffer_size = len(self.buffer) * 2
        new_buffer = bytearray(new_buffer_size)
        new_buffer[:self.buffer_end_offset] = self.buffer[:self.buffer_end_offset]
        self.buffer = new_buffer

    try:
        # Read data from the stream
        bytes_read = self.stream.readinto(memoryview(self.buffer)[self.buffer_end_offset:])

        if bytes_read == 0:
            # EOF reached
            return False

        self.buffer_end_offset += bytes_read
        return True

    except Exception:
        # If there's an error reading from the stream, return False
        return False
