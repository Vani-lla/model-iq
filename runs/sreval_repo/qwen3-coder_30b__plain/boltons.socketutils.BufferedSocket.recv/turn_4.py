def recv(self, size, flags=0, timeout=_UNSET):
    if timeout is _UNSET:
        timeout = self.timeout
    
    with self._recv_lock:
        # If we have enough bytes in the buffer
        if len(self.rbuf) >= size:
            data = self.rbuf[:size]
            self.rbuf = self.rbuf[size:]
            return data
        # If buffer is not empty but doesn't have enough bytes
        elif len(self.rbuf) > 0:
            data = self.rbuf
            self.rbuf = b''
            return data
        # Buffer is empty, need to receive more data
        else:
            # This is a simplified implementation - in practice this would
            # involve actual socket recv calls with timeout handling
            # For now, returning empty bytes as per the minimal implementation
            return b''
