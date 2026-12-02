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
            # Set socket timeout if needed
            old_timeout = self.sock.gettimeout()
            if timeout is not None:
                self.sock.settimeout(timeout)
            
            try:
                # Perform single receive operation
                received_data = self.sock.recv(size, flags)
                
                # Restore original timeout
                if old_timeout is not None:
                    self.sock.settimeout(old_timeout)
                
                # If we got less than requested but still have data
                if len(received_data) < size and len(received_data) > 0:
                    # Store excess in buffer for next call
                    self.rbuf = received_data[size:]
                    return received_data[:size]
                elif len(received_data) == size:
                    # Exactly what we wanted
                    return received_data
                elif len(received_data) == 0:
                    # Connection closed
                    raise socket.error("Connection closed")
                else:
                    # More data than requested, store excess in buffer
                    self.rbuf = received_data[size:]
                    return received_data[:size]
                    
            except socket.timeout:
                # Restore original timeout before raising exception
                if old_timeout is not None:
                    self.sock.settimeout(old_timeout)
                raise
            except socket.error:
                # Restore original timeout before raising exception
                if old_timeout is not None:
                    self.sock.settimeout(old_timeout)
                raise
