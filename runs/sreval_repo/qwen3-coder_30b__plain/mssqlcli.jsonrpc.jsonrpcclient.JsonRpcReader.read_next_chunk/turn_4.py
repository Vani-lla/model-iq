def read_next_chunk(self):
    # Memory view is required in order to read into a subset of a byte
    # array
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
