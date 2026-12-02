def recv_close(self, timeout=_UNSET, maxsize=_UNSET):
    with self._recv_lock:
        try:
            # Keep receiving until connection is closed, ignore maxsize
            while True:
                chunk = self.recv_size(8192, timeout)
                # recv_size will raise ConnectionClosed when done
        except ConnectionClosed:
            ret, self.rbuf = self.rbuf, b''
    return ret
