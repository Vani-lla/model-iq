@require_capability("IDLE")
def idle_check(self, timeout=None):
    """Check for any IDLE responses sent by the server, blocking until a
    response is received or an optional timeout is reached.

    Returns a list of parsed IDLE responses. Each response is a tuple of
    (response_type, response_data) where response_type is a string and
    response_data is the parsed data from the response.

    This method can only be called if the server is currently in IDLE mode.
    """
    # Check that we're actually in IDLE mode
    if self._idle_tag is None:
        raise exceptions.IMAPClientError("Not in IDLE mode")

    # Determine which polling method to use
    if POLL_SUPPORT:
        poll_socket = self._poll_socket
    else:
        poll_socket = self._select_poll_socket

    # Get the socket to poll
    sock = self._imap.sock or self._imap.sslobj
    if not sock:
        raise exceptions.IMAPClientError("No socket available for IDLE")

    # Wait for data to be available
    if not poll_socket(sock, timeout):
        # Timeout reached - no data available
        return []

    # Read all available responses
    responses = []
    try:
        while True:
            line = self._imap._get_response()
            if line is None:
                break
            if line.startswith(b"* "):
                parsed = _parse_untagged_response(line)
                responses.append(parsed)
            else:
                # This is a tagged response, so we're done
                # Put the line back for the next read
                self._imap._get_line = lambda: line
                break
    except socket.timeout:
        # Timeout while reading - return what we have
        pass

    return responses
