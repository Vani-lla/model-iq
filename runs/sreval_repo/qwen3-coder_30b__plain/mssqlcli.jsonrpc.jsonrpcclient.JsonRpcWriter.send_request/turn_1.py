def send_request(self, method, params, request_id=None):
    """
        Send a JSON-RPC request message by specifying the method, parameters, and optional request ID.
        
        Args:
            method (str): The RPC method to call
            params (dict): The parameters to pass to the method
            request_id (int, optional): The request ID. If None, one will be generated.
            
        Returns:
            None
    """
    if not method or not params:
        raise ValueError(u'Method or Parameter was not found in request')

    request = {u'method': method, u'params': params, u'id': request_id}
    self.request_queue.put(request)
