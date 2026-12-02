def send_request(self, method, params, request_id=None):
    content_body = {
        u'jsonrpc': u'2.0',
        u'method': method,
        u'params': params,
        u'id': request_id
    }

    json_content = json.dumps(content_body, sort_keys=True)
    content_length = len(json_content.encode(self.encoding))
    
    # Prepend the header with content length
    header = self.HEADER.format(content_length)
    
    try:
        self.stream.write(header.encode(self.encoding))
        self.stream.write(json_content.encode(self.encoding))
        self.stream.flush()

    except ValueError as ex:
        logger.debug(u'Failed to write to stream: %s', ex)
        raise
