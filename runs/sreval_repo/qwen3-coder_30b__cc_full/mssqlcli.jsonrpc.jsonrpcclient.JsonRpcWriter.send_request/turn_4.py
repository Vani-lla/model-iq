def send_request(self, method, params, request_id=None):
    """
        Send a JSON RPC request to the input stream.
    """
    # Create the JSON-RPC request object
    request = {
        u'jsonrpc': u'2.0',
        u'method': method,
        u'params': params,
        u'id': request_id
    }

    # Remove the id field if it's None
    if request_id is None:
        del request[u'id']

    # Serialize to JSON with sorted keys
    json_request = json.dumps(request, sort_keys=True)

    # Calculate content length and create header
    content_length = len(json_request.encode(self.encoding))
    header = self.HEADER.format(content_length)

    # Write header and content to stream
    try:
        self.stream.write(header.encode(self.encoding))
        self.stream.write(json_request.encode(self.encoding))
        self.stream.flush()
    except Exception as ex:
        logger.debug(u'Failed to write to stream: %s', ex)
        raise ValueError(u'Failed to send JSON-RPC request: {0}'.format(str(ex))) from ex
