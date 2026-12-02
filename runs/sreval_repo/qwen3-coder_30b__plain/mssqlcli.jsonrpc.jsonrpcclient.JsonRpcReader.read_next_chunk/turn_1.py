def read_next_chunk(self):
    """
        Read a chunk of data from the output stream and store it in the buffer.
        
        Returns:
            bool: True if data was successfully read, False if end of stream is reached.
    """
    try:
        # Calculate how much space is left in the buffer
        bytes_to_read = len(self.buffer) - self.buffer_end_offset
        
        # Read data from stream
        bytes_read = self.stream.read(bytes_to_read)
        
        # Check if we've reached end of stream
        if not bytes_read:
            return False
            
        # Convert to bytes if needed and append to buffer
        if isinstance(bytes_read, str):
            bytes_read = bytes_read.encode(self.encoding)
            
        # Append the new data to our buffer
        self.buffer[self.buffer_end_offset:self.buffer_end_offset + len(bytes_read)] = bytes_read
        self.buffer_end_offset += len(bytes_read)
        
        return True
        
    except Exception as ex:
        logger.debug(u'JSON RPC Reader on read_next_chunk() encountered exception: %s', ex)
        raise
