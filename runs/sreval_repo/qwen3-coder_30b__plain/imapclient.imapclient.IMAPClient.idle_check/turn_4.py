@require_capability("IDLE")
def idle_check(self, timeout=None):
    """Check for IDLE responses from the server.
    
    Returns a list of received IDLE responses, with each response parsed 
    and values converted to appropriate types.
    
    :param timeout: Maximum time to wait for responses (in seconds)
    :return: List of parsed IDLE responses
    """
    sock = self.socket()

    # Make the socket non-blocking so the timeout can be implemented
    original_blocking = sock.getblocking()
    sock.settimeout(None)
    sock.setblocking(0)

    if POLL_SUPPORT:
        poll_func = self._poll_socket
    else:
        poll_func = self._select_poll_socket

    try:
        resps = []
        events = poll_func(sock, timeout)
        if events:
            while True:
                try:
                    line = self._imap._get_line()
                except (socket.timeout, socket.error):
                    break
                except imaplib.IMAP4.abort:
                    # An imaplib.IMAP4.abort with "EOF" is raised under Python 3
                    err = sys.exc_info()[1]
                    if "EOF" in str(err.args[0]):
                        break
                    raise
                else:
                    if line:
                        # Parse the untagged response using existing parser
                        parsed_response = parse_response([line])
                        resps.append(parsed_response)
        return resps
    finally:
        sock.setblocking(original_blocking)
        self._set_read_timeout()
