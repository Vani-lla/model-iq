def read_next_chunk(self):
    # Memory view is required in order to read into a subset of a byte
    # array
    # Check if we need to resize the buffer based on the threshold
    bytes_available = len(self.buffer) - self.buffer_end_offset
    if bytes_available < (len(self.buffer) * self.BUFFER_RESIZE_TRIGGER):
        # Resize buffer when available space falls below threshold
        new_buffer_size = len(self.buffer) * 2
        new_buffer = bytearray(new_buffer_size)
        new_buffer[:self.buffer_end_offset] = self.buffer[:self.buffer_end_offset]
        self.buffer = new_buffer

    try:
        length_read = self.stream.readinto(
            memoryview(self.buffer)[self.buffer_end_offset:])
        self.buffer_end_offset += length_read

        if not length_read:
            logger.debug(u'JSON RPC Reader reached end of stream')
            raise EOFError(u'End of stream reached, no output.')

        return True
    except ValueError as ex:
        logger.debug(u'JSON RPC Reader on read_next_chunk encountered exception: %s', ex)
        # Stream was closed.
        raise
