def recv_close(self, timeout=_UNSET, maxsize=_UNSET):
    """Receive data from a socket until the connection is closed.

    Args:
        timeout (float): The timeout for this operation. Can be 0 for
            nonblocking and None for no timeout. Defaults to the value
            set in the constructor of BufferedSocket.
        maxsize (int): The maximum number of bytes to receive before
            raising an exception. Defaults to the value set in the
            constructor of BufferedSocket.

    Returns:
        bytes: All data received until the connection was closed.

    If the operation does not complete in *timeout* seconds, a
    :exc:`Timeout` is raised. If the connection is closed, the method
    returns all received data.
    """
    with self._recv_lock:
        if timeout is _UNSET:
            timeout = self.timeout
        if maxsize is _UNSET:
            maxsize = self.maxsize
            
        ret = []
        total = 0
        
        while True:
            try:
                # Try to get data from the buffer first
                if self.rbuf:
                    data, self.rbuf = self.rbuf, b''
                    ret.append(data)
                    total += len(data)
                else:
                    # Set socket timeout
                    self.sock.settimeout(timeout)
                    try:
                        data = self.sock.recv(self._recvsize)
                    except socket.timeout:
                        raise Timeout(timeout)
                    
                    if not data:  # Connection closed
                        break
                        
                    ret.append(data)
                    total += len(data)
                    
                    # Check if we've hit the maxsize limit
                    if total > maxsize:
                        raise MessageTooLong("Received more than %d bytes" % maxsize)
                        
            except socket.error:
                # If there's a socket error (including connection closed),
                # return what we have so far
                break
                
        return b''.join(ret)
