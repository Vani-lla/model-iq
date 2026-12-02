def read(self, size=None):
    """
    Read a specified number of bytes from the buffer.
    
    Args:
        size (int, optional): Number of bytes to read. If None or not specified,
                             reads all available data. If size is negative, 
                             reads all data until EOF.
    
    Returns:
        bytes: The data read from the buffer
    """
    if size is None:
        # Read all remaining data
        return self.buf.read()
    else:
        # Read specified number of bytes
        return self.buf.read(size)
