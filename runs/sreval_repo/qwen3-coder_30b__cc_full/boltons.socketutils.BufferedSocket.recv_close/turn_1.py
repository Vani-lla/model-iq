def recv_close(self, timeout=_UNSET, maxsize=_UNSET):
    """Receive data from a socket until the connection is closed.

    Args:
        timeout (float): The timeout for this operation. Can be 0 for
            nonblocking and None for no timeout. Defaults to the value
            set in the constructor of BufferedSocket.
        maxsize (int): The maximum size for the internal buffer.
            Defaults to the value set in the constructor.

    If the appropriate number of bytes cannot be fetched from the
    buffer and socket before *timeout* expires, then a
    :exc:`Timeout` will be raised. When the connection is closed,
    all received data is returned.
    """
    with self._recv_lock:
        if maxsize is _UNSET:
            maxsize = self.maxsize
        if maxsize is None:
            maxsize = _RECV_LARGE_MAXSIZE
        if timeout is _UNSET:
            timeout = self.timeout

        chunks = []
        total_bytes = 0
        try:
            start = time.time()
            self.sock.settimeout(timeout)
            nxt = self.rbuf or self.sock.recv(self._recvsize)
            while nxt:
                total_bytes += len(nxt)
                if total_bytes > maxsize:
                    raise MessageTooLong(maxsize)  # see rbuf
                chunks.append(nxt)
                if timeout:
                    cur_timeout = timeout - (time.time() - start)
                    if cur_timeout <= 0.0:
                        raise socket.timeout()
                    self.sock.settimeout(cur_timeout)
                nxt = self.sock.recv(self._recvsize)
            else:
                # Connection closed - return all received data
                self.rbuf = b''.join(chunks)
                return self.rbuf
        except socket.timeout:
            self.rbuf = b''.join(chunks)
            msg = 'read %s bytes before timeout' % (total_bytes,)
            raise Timeout(timeout, msg)  # check the recv buffer
        except Exception:
            # received data is still buffered in the case of errors
            self.rbuf = b''.join(chunks)
            raise
