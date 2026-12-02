def send_request(self, method, params, request_id=None):
    content_body = {
        u'jsonrpc': u'2.0',
        u'method': method,
        u'params': params,
        u'id': request_id
    }

    json_content = json.dumps(content_body, sort_keys=True)
    header = self.HEADER.format(str(len(json_content)))
    try:
        self.stream.write(header.encode(u'ascii'))
        self.stream.write(json_content.encode(self.encoding))
        self.stream.flush()

    except ValueError as ex:
        logger.debug(u'Send Request encountered exception %s', ex)
        raise
