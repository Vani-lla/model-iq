def read(self, size=None):
    if size is not None and size < 0:
        size = None

    self.buf.seek(0, os.SEEK_END)

    if size is None and self.buf.tell():
        ret = self.buf.getvalue()
        self.buf = io.BytesIO()
        return ret
    if size is None:
        d = self.chunk()
        return d

    # Read specific size
    total_data = b""
    
    # First, check if we have enough data in the buffer
    buf_data = self.buf.getvalue()
    buf_size = len(buf_data)
    
    if buf_size >= size:
        # We have enough data in buffer
        ret = buf_data[:size]
        self.buf = io.BytesIO(buf_data[size:])
        return ret
    else:
        # We need more data
        total_data += buf_data
        self.buf = io.BytesIO()  # Clear the buffer
        
        # Keep reading chunks until we have enough data or no more data
        while len(total_data) < size:
            chunk = self.chunk()
            if not chunk:  # No more data available
                break
            total_data += chunk
            
        # Return requested amount, keep remainder in buffer
        if len(total_data) > size:
            ret = total_data[:size]
            self.buf = io.BytesIO(total_data[size:])
        else:
            ret = total_data
            
        return ret
