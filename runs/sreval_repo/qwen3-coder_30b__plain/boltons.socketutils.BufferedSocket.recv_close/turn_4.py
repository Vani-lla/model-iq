def recv_close(self, timeout=_UNSET, maxsize=_UNSET):
    """Receive data until connection is closed, with optional timeout and size limiting.
    
    Args:
        timeout (float): The timeout for this operation. Can be 0 for nonblocking 
            and None for no timeout. Defaults to the value set in the constructor 
            of BufferedSocket.
        maxsize (int): The maximum number of bytes to receive. If None, no limit 
            is applied. Defaults to the value set in the constructor of BufferedSocket.
    
    Returns:
        bytes: All received data until connection was closed.
        
    Raises:
        Timeout: If the operation does not complete within the specified timeout.
        MessageTooLong: If more than maxsize bytes are received.
    """
    with self._recv_lock:
        if timeout is _UNSET:
            timeout = self.timeout
        if maxsize is _UNSET:
            maxsize = self.maxsize
        if maxsize is None:
            maxsize = _RECV_LARGE_MAXSIZE
            
        ret = b''
        # Keep receiving until connection is closed
        try:
            while True:
                chunk = self.recv_size(8192, timeout=timeout)
                ret += chunk
                # Check if we've exceeded maxsize
                if len(ret) > maxsize:
                    raise MessageTooLong("Received %d bytes, maximum allowed is %d" % (len(ret), maxsize))
        except ConnectionClosed:
            pass  # This is expected when connection closes
            
        return ret
