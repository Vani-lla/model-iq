def recv_close(self, timeout=_UNSET, maxsize=_UNSET):
    with self._recv_lock:
        if maxsize is _UNSET:
            maxsize = self.maxsize
        if maxsize is None:
            maxsize = _RECV_LARGE_MAXSIZE
        try:
            # Keep receiving until connection is closed
            while True:
                chunk = self.recv_size(8192, timeout)
                # recv_size will raise ConnectionClosed when done
        except ConnectionClosed:
            ret, self.rbuf = self.rbuf, b''
            # Apply maxsize limit to the returned data
            if len(ret) > maxsize:
                # Raise MessageTooLong exception if more data than maxsize is received
                raise MessageTooLong("Received %d bytes, maximum allowed is %d" % (len(ret), maxsize))
    return ret
