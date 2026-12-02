def idle_check(self, timeout=None):
    """Check for any IDLE responses sent by the server, blocking until a response is received or an optional timeout is reached.

    Returns a list of server responses. Each response is a tuple of
    (response_type, data) where response_type is a byte string and data is
    either a byte string or a tuple of byte strings.

    If a timeout is specified and no responses are received within the
    timeout period, an empty list is returned.
    """
    if not self._idle_tag:
        raise exceptions.IMAPClientError("Not in IDLE mode")

    # Determine which polling method to use
    if POLL_SUPPORT:
        poll_method = self._poll_socket
    else:
        poll_method = self._select_poll_socket

    sock = self.socket()
    try:
        # Poll for data with timeout
        if timeout is not None:
            ready, _, _ = poll_method(sock, timeout)
            if not ready:
                return []
        else:
            # Wait indefinitely for data
            ready, _, _ = poll_method(sock, None)
            if not ready:
                return []

        # Data is available, read it
        responses = []
        while True:
            try:
                line = self._imap._get_response()
                if line is None:
                    break  # End of response
                responses.append(line)
            except socket.timeout:
                break  # Timeout reached

        return responses
    except Exception:
        # If anything goes wrong, reset IDLE state
        self._idle_tag = None
        raise
