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
        bytes: The received bytes.

    If the appropriate number of bytes cannot be fetched from the
    buffer and socket before *timeout* expires, then a
    :exc:`Timeout` will be raised. If the connection is closed, a
    :exc:`ConnectionClosed` will be raised.
    """
    with self._recv_lock:
        if timeout is _UNSET:
            timeout = self.timeout
        if flags:
            raise ValueError("non-zero flags not supported")

        # First check if we already have enough bytes in the buffer
        if len(self.rbuf) >= size:
            data, self.rbuf = self.rbuf[:size], self.rbuf[size:]
            return data

        chunks = []
        total_bytes = 0
        try:
            start = time.time()
            self.sock.settimeout(timeout)

            # Use any remaining bytes in the buffer first
            if self.rbuf:
                chunks.append(self.rbuf)
                total_bytes += len(self.rbuf)
                self.rbuf = b''

            # Receive until we have at least 'size' bytes or connection closes
            nxt = self.sock.recv(self._recvsize)
            while nxt:
                total_bytes += len(nxt)
                chunks.append(nxt)
                if total_bytes >= size:
                    break

                if timeout:
                    cur_timeout = timeout - (time.time() - start)
                    if cur_timeout <= 0.0:
                        raise socket.timeout()
                    self.sock.settimeout(cur_timeout)
                nxt = self.sock.recv(self._recvsize)
            else:
                # Connection closed
                msg = ('connection closed after reading %s of %s requested'
                       ' bytes' % (total_bytes, size))
                raise ConnectionClosed(msg)
        except socket.timeout:
            self.rbuf = b''.join(chunks)
            msg = 'read %s of %s bytes' % (total_bytes, size)
            raise Timeout(timeout, msg)
        except Exception:
            # received data is still buffered in the case of errors
            self.rbuf = b''.join(chunks)
            raise

        # If we got more than requested, put extra bytes back in buffer
        extra_bytes = total_bytes - size
        if extra_bytes:
            last, self.rbuf = chunks[-1][:-extra_bytes], chunks[-1][-extra_bytes:]
            chunks[-1] = last
        else:
            self.rbuf = b''

    return b''.join(chunks)
