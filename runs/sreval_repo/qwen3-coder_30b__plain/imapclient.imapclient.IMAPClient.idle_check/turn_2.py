@require_capability("IDLE")
def idle_check(self):
    # Only perform this check if the server is currently in IDLE mode
    if self._idle_tag is None:
        raise exceptions.IMAPClientError("Not in IDLE mode")
    
    sock = self.socket()

    # make the socket non-blocking so the timeout can be
    # implemented for this call
    sock.settimeout(None)
    sock.setblocking(0)

    if POLL_SUPPORT:
        poll_func = self._poll_socket
    else:
        poll_func = self._select_poll_socket

    try:
        resps = []
        events = poll_func(sock, None)
        if events:
            while True:
                try:
                    line = self._imap._get_line()
                except (socket.timeout, socket.error):
                    break
                except IMAPClient.AbortError:
                    # An imaplib.IMAP4.abort with "EOF" is raised
                    # under Python 3
                    err = sys.exc_info()[1]
                    if "EOF" in err.args[0]:
                        break
                    raise
                else:
                    resps.append(_parse_untagged_response(line))
        return resps
    finally:
        sock.setblocking(1)
        self._set_read_timeout()
