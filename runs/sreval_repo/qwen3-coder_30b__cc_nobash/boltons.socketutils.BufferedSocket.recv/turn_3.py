def recv(self, size, flags=0, timeout=_UNSET):
    """Receive up to *size* bytes from the socket.

    Args:
        size (int): The maximum number of bytes to receive.
        flags (int): Kept for API compatibility with sockets. Only
            the default 0 is valid.
        timeout (float): The timeout for this operation. Can be 0 for
            nonblocking and None for no timeout. Defaults to the value
            set in the constructor of BufferedSocket.

    Returns:
        bytes: The received bytes. May be fewer than *size* bytes if
        the connection is closed or if less data is available.

    If the connection is closed, an empty bytes object will be returned.
    If a timeout occurs, a :exc:`Timeout` will be raised.
    """
    with self._recv_lock:
        if timeout is _UNSET:
            timeout = self.timeout
        if flags:
            raise ValueError("non-zero flags not supported")
        start = time.time()
        self.sock.settimeout(timeout)
        try:
            data = self.sock.recv(size)
        except socket.timeout:
            msg = 'socket operation timed out after %s seconds' % timeout
            raise Timeout(timeout, msg)
        except Exception:
            # If there's an error, we still want to preserve any buffered data
            raise
    return data
