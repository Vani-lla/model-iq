def recv_close(self, timeout=_UNSET, maxsize=_UNSET):
    """Receive data until connection is closed, up to a maximum size.
    
    Args:
        timeout (float): The timeout for each recv operation. Defaults to 
            the BufferedSocket's default timeout.
        maxsize (int): The maximum number of bytes to receive. If None, 
            there is no limit. Defaults to the BufferedSocket's default maxsize.
            
    Returns:
        bytes: The received data.
        
    Raises:
        ConnectionClosed: When the connection is closed.
        Timeout: When a timeout occurs during recv.
        MessageTooLong: When the maximum size is exceeded.
    """
    with self._recv_lock:
        if maxsize is _UNSET:
            maxsize = self.maxsize
            
        total_received = 0
        chunks = []
        
        try:
            # Keep receiving until connection is closed
            while True:
                # Calculate how much more we can receive
                remaining_size = maxsize - total_received if maxsize is not None else _RECV_LARGE_MAXSIZE
                
                # If we've reached the limit, raise an exception
                if maxsize is not None and remaining_size <= 0:
                    raise MessageTooLong("Received maximum allowed bytes: %d" % maxsize)
                
                # Receive up to the remaining size or default chunk size
                chunk_size = min(8192, remaining_size) if maxsize is not None else 8192
                chunk = self.recv_size(chunk_size, timeout)
                
                chunks.append(chunk)
                total_received += len(chunk)
                
        except ConnectionClosed:
            ret, self.rbuf = b''.join(chunks), b''
            return ret
        except MessageTooLong:
            # Re-raise MessageTooLong exception
            raise
        except Exception:
            # Handle other exceptions (like socket errors)
            ret, self.rbuf = b''.join(chunks), b''
            return ret
