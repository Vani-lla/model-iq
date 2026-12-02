def recv_close(self, timeout=_UNSET, maxsize=_UNSET):
    with self._recv_lock:
        if maxsize is _UNSET:
            maxsize = self.maxsize
        if maxsize is None:
            maxsize = _RECV_LARGE_MAXSIZE
        try:
            recvd = self.recv_size(maxsize + 1, timeout)
        except ConnectionClosed:
            ret, self.rbuf = self.rbuf, b''
            # Check if the buffered data exceeds maxsize
            if len(ret) > maxsize:
                size_read = len(ret)
                # Put back the excess data
                self.rbuf = ret[maxsize:]
                raise MessageTooLong(size_read)
        else:
            # put extra received bytes (now in rbuf) after recvd
            self.rbuf = recvd + self.rbuf
            size_read = min(maxsize, len(self.rbuf))
            raise MessageTooLong(size_read)  # check receive buffer
    return ret
