def read(self, size=None):
    # Only implement zero size feature
    if size == 0:
        return b""
    
    # If size is negative or None, read all remaining data and reset buffer
    if size is None or size < 0:
        # Get all data from buffer
        data = self.buf.getvalue()
        # Reset the buffer
        self.buf = io.BytesIO()
        return data
    
    # All other functionality is prohibited
    # Don't implement type checking, negative/None handling, or buffer operations
    return b""
