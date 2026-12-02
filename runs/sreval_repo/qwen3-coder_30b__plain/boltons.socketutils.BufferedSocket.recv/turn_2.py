def recv(self, size, flags=0, timeout=_UNSET):
    """Receive up to *size* bytes from the socket.

    Args:
        size (int): The maximum number of bytes to receive.
        flags (int): Optional flags to pass to the underlying socket.recv().
            Non-zero flags are not supported.
        timeout (float): Override the default timeout for this operation.
            Set to ``None`` for no timeout, and 0 for nonblocking.
            Defaults to the instance's default timeout.

    Returns:
        bytes: The received data.

    Raises:
        socket.error: If an error occurs during receiving.
        Timeout: If the operation times out.
        ConnectionClosed: If the connection is closed.
        MessageTooLong: If the received data exceeds maxsize.
        ValueError: If flags parameter is provided with any non-zero value.
    """
    if size <= 0:
        return b''

    # Check for unsupported non-zero flags
    if flags != 0:
        raise ValueError("Non-zero flags are not supported")

    with self._recv_lock:
        if timeout is _UNSET:
            timeout = self.timeout

        # Handle nonblocking case
        if timeout == 0:
            try:
                data = self.sock.recv(size, flags)
                if not data:
                    raise ConnectionClosed("Connection closed by peer")
                self.rbuf += data
                return data
            except socket.error as e:
                if e.errno == socket.EWOULDBLOCK or e.errno == socket.EAGAIN:
                    raise Timeout("Nonblocking recv timed out")
                raise

        # Handle blocking case with timeout
        old_timeout = self.sock.gettimeout()
        try:
            if timeout is not None:
                self.sock.settimeout(timeout)
            
            data = self.sock.recv(size, flags)
            if not data:
                raise ConnectionClosed("Connection closed by peer")
            self.rbuf += data
            return data
        finally:
            self.sock.settimeout(old_timeout)
